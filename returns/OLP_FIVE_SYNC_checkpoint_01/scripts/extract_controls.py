# SPDX-License-Identifier: MIT
from restore import *
current=sys.argv[1]
for pat,prefix in [('OLP_FIVE_SYNC_MODEL.zip',('scripts_of_the_previous_run/','marathi_','README.md','HOW_THE_RUN_WORKED.md')),('*_RULES*',('ERRATA_','UPSTREAM_')),('*SHARED*',('tools/','patch_releases/')),('*CONT_HISTORY*',('english/',)),('*RECORD*',('messages_to_gemini/','reports_from_gemini/'))]:
 extract(next(Path('upload').glob(pat)),Path('src'),lambda x:x.startswith(prefix))
extract('depot/OPEN_PR_DIFFS_20261213.zip',Path('src/updated'))
extract('upload/OLP_FIVE_SYNC_HISTORY_FIVE.zip',Path('src'),lambda x:x.startswith('history/'+current+'/'))
