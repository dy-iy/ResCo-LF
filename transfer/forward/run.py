"""兼容原运行命令，默认使用 YouTube_to_SMS 的双聚合器流程。"""

import sys

sys.dont_write_bytecode = True

from run_transfer import main


if __name__ == "__main__":
    main()
