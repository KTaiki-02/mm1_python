import pathlib
import sys

import mm1_python
import mm1_python.event
from utils import logger_set

# パスを通す (setup.pyを作成し、pip install -e . を行えば必要ないはず)
module_path = pathlib.Path(__file__).parent.parent.resolve()
if module_path not in sys.path:
    sys.path.append(str(module_path))

# 絶対にmoduleを呼び出す前にloggerの設定が必要
# 後に設定した場合、moduleの方のlogger設定になってしまう。


logger = logger_set.get_logger(
    debug=False,
    filename=".log/sample.log",
)


logger.info("info message")
logger.debug("debug message")  # debugなしなので、出力されない
logger.error("error message")


message = mm1_python.event.hello_event()
