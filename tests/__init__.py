from enum import StrEnum
from .secrets import TEST_USERNAME, TEST_PASSWORD

TEST_FRAMEWORK_ASYNC = 'async'
TEST_FRAMEWORK_SYNC = 'sync'

PERSISTED_INFO_PATH_H2D_APP = ".persisted_info.json"
PERSISTED_INFO_PATH_H2D_WEB = ".persisted_info_web.json"
TEST_FLAGS = {
    "IGNORE_RATE_LIMIT": True,
}