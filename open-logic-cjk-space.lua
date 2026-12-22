-- open-logic-cjk-space.lua: no space between two Chinese characters.
--
-- Chinese text has no spaces between its characters, but the source has spaces and line ends next to commands, as in
-- "的每个 !!{element} 也都是" (a term), "由 \olref{...}" (a reference) or "\emph{...} 的", and ties before references
-- ("虽然~\olref{...}"). LuaTeX-ja drops a line end only directly after a Chinese character, so these were printed as
-- gaps. This filter removes such a space when the nearest printing nodes on both sides are Chinese characters, looking
-- past links, writes, marks and kerns of width zero. A space is the glue of a space or a line end in the source
-- (subtype spaceskip or xspaceskip), or that glue as LaTeX puts it back after an italic correction before \textbf and
-- the like (subtype userskip right after the correction). The penalty of a tie stays, so the line still does not break
-- there. \quad, \hspace and an ideographic space (U+3000) are kept. The filter runs before LuaTeX-ja, which then
-- spaces the two characters as it spaces any two Chinese characters. open-logic-config.sty loads it with LuaLaTeX.
-- Written by Claude Opus 5.5 at effort max for the Chinese translation of the Open Logic Project, 22 Dec 2026.

if olp_cjk_space then return end  -- loaded once
olp_cjk_space = true

local GLYPH, GLUE, KERN = node.id("glyph"), node.id("glue"), node.id("kern")
local WHATSIT, MARK, INS, ADJUST = node.id("whatsit"), node.id("mark"), node.id("ins"), node.id("adjust")
local BOUNDARY, PENALTY = node.id("boundary"), node.id("penalty")
local USERSKIP, SPACESKIP, XSPACESKIP, ITALIC = 0, 13, 14, 3

-- Chinese characters and the characters of Chinese typesetting: CJK radicals and symbols, punctuation (U+3000 to U+303F),
-- kana and bopomofo, the ideographs with their extensions and compatibility forms, and the full-width forms
local RANGES = {
  {0x2E80, 0x2FDF}, {0x3000, 0x30FF}, {0x3100, 0x312F}, {0x3190, 0x31FF}, {0x3200, 0x4DBF}, {0x4E00, 0x9FFF},
  {0xF900, 0xFAFF}, {0xFE10, 0xFE1F}, {0xFE30, 0xFE4F}, {0xFF00, 0xFFEF}, {0x20000, 0x3FFFF},
}
local function chinese(n)
  if n.id ~= GLYPH then return false end
  local c = n.char
  for _, r in ipairs(RANGES) do
    if c >= r[1] and c <= r[2] then return true end
  end
  return false
end

-- the nearest node in direction step ("prev" or "next") that prints or breaks: past links, writes, marks, inserts and
-- kerns of width zero (or italic corrections)
local function neighbour(n, step)
  n = n[step]
  while n do
    local id = n.id
    if id == WHATSIT or id == MARK or id == INS or id == ADJUST or id == BOUNDARY
       or (id == KERN and (n.kern == 0 or n.subtype == ITALIC)) then
      n = n[step]
    else
      return n
    end
  end
  return nil
end

local function space(n)
  if n.id ~= GLUE then return false end
  if n.subtype == SPACESKIP or n.subtype == XSPACESKIP then return true end
  local p = n.prev
  return n.subtype == USERSKIP and p ~= nil and p.id == KERN and p.subtype == ITALIC
end

local function filter(head)
  local n = head
  while n do
    local following = n.next
    if space(n) then
      local a, b = neighbour(n, "prev"), neighbour(n, "next")
      if a and a.id == PENALTY and a.penalty >= 10000 then
        a = neighbour(a, "prev")
      end
      if a and b and chinese(a) and chinese(b) then
        head = node.remove(head, n)
        node.free(n)
      end
    end
    n = following
  end
  return head
end

-- first in each list callback, before LuaTeX-ja and luaotfload (a LaTeX without callback rules runs it last, where it
-- finds no Chinese glyphs and changes nothing)
for _, cb in ipairs({"pre_linebreak_filter", "hpack_filter"}) do
  local others = luatexbase.callback_descriptions(cb)
  luatexbase.add_to_callback(cb, filter, "olp.cjk-space")
  if luatexbase.declare_callback_rule then
    for _, d in ipairs(others) do
      luatexbase.declare_callback_rule(cb, "olp.cjk-space", "before", d)
    end
  end
end
