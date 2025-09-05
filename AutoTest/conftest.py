import allure
import pytest
from common.log import log
from po.event import Event
from po.home_page import HomePage
from settings import *


@pytest.fixture(scope="class")
def login():
    global driver
    driver = HomePage()
    Event.event_login(driver, ENV.user_name, ENV.pass_word)
    yield driver
    driver.quit()


@pytest.fixture(scope="class")
def open_homepage():
    global driver
    driver = HomePage()
    driver.get(ENV.url)
    yield driver
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    pytest 测试报告生成钩子，失败时自动截图
    :param item: 测试用例
    :param call: 测试步骤
    :return:
    """
    out = yield
    result = out.get_result()
    log.info(f'test report:{result}')
    log.info(f"execution time-consuming:{round(call.duration, 2)}second")

    # 只在测试执行阶段失败时截图
    if result.failed and result.when == 'call':
        try:
            # 尝试从测试用例的fixture中获取driver实例
            driver = None

            # 检查是否有open_homepage fixture
            if hasattr(item, 'funcargs') and 'open_homepage' in item.funcargs:
                driver = item.funcargs['open_homepage']

            # 如果没有open_homepage，检查是否有login fixture
            if driver is None and hasattr(item, 'funcargs') and 'login' in item.funcargs:
                driver = item.funcargs['login']

            # 如果找到了driver，进行截图
            if driver is not None:
                log.info('Capturing error screenshot...')
                # 使用基类方法进行截图并附加到Allure报告
                driver.allure_save_screenshot(f"error_screenshot_{item.name}")

        except Exception as e:
            log.warning(f"Failed to capture screenshot: {e}")