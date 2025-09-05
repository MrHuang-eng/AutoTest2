import os.path
import re
import time
from time import sleep

import allure
from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from common.log import log
from common.sql import MysqlAuto
from config.conf import ALLURE_IMG_DIR
from settings import DBSql


class Base():
    auto_api_db = None

    def __init__(self, driver=None):
        if driver:
            # 后续复用即可
            self.driver = driver
        else:
            # 首次为none,打开一个页面
            self.driver = webdriver.Chrome()
            self.driver.implicitly_wait(10)
            self.driver.maximize_window()

            # 初始化数据(删除所有用户和订单信息，并创建全新的测试账号【test123456】)
            MysqlAuto().execute(DBSql.sql_list)

    def get(self, url):
        """
        重写方法，使其支持额外的功能
        """
        try:
            self.driver.get(url)
            return self.driver
        except Exception as e:
            raise e

    def quit(self):
        """
        重写方法，使其支持额外的功能
        """
        try:
            self.driver.quit()
        except Exception as e:
            raise e

    def alert_text(self):
        """
        重写方法，使其支持额外的功能
        """
        try:
            alert = self.driver.switch_to.alert
            text = alert.text
            log.info(text)
            alert.accept()
            return text
        except Exception as e:
            raise e

    def click_alert(self):
        """点击alert确定"""
        try:
            # 切换到alert
            alert = self.driver.switch_to.alert
            # 点击alert上的按钮
            alert.accept()  # 点击确认按钮
        except Exception as e:
            raise e

    @allure.step('鼠标左键单击')
    def sel_click(self, sel, timeout=20):
        """
        鼠标左键单击(元素是否可见并且是enable的，代表可点击)
        https://www.cnblogs.com/an5456/p/11279879.html 文章地址
        """
        try:
            # WebDriverWait(drive,timeout).until(expected_conditions.element_to_be_clickable(by,sel))).click()
            WebDriverWait(self.driver, timeout).until(expected_conditions.element_to_be_clickable((sel))).click()
            sleep(0.2)
            selen = re.sub('[^\u4e00-\u9fa5]+', '', str(sel))
            if len(selen) > 0:
                log.info(f"点击,{selen}")
                return True
        except Exception as e:
            log.error(f"无法定位到该元素,{sel},异常为:\n{e}")
            raise e

    def switch_to_iframe(self, locator=None, timeout=10):
        """
        切换到指定的 iframe
        :param locator: iframe 的定位器，可以是以下类型：
            - None: 切换到默认内容（主文档）
            - int: iframe 的索引（从0开始）
            - str: iframe 的 id 或 name
            - tuple: iframe 的元素定位器，如 (By.ID, "iframe_id")
        :param timeout: 等待 iframe 可用的超时时间（秒）
        :return: None
        """
        try:
            # 切换到默认内容
            self.driver.switch_to.default_content()

            # 如果没有提供定位器，直接返回（保持在默认内容）
            if locator is None:
                log.info("切换到默认内容")
                return

            # 根据不同的定位器类型切换到相应的 iframe
            if isinstance(locator, int):
                # 通过索引切换
                log.info(f"通过索引切换到 iframe: {locator}")
                self.driver.switch_to.frame(locator)

            elif isinstance(locator, str):
                # 通过 id 或 name 切换
                log.info(f"通过 id/name 切换到 iframe: {locator}")
                self.driver.switch_to.frame(locator)

            elif isinstance(locator, tuple):
                # 通过元素定位器切换
                log.info(f"通过元素定位切换到 iframe: {locator}")
                # 等待 iframe 元素出现
                iframe_element = self.wait_until_visible(locator, timeout=timeout)
                self.driver.switch_to.frame(iframe_element)

            else:
                raise ValueError(f"不支持的定位器类型: {type(locator)}")

            log.info("成功切换到 iframe")

        except Exception as e:
            log.error(f"切换到 iframe 失败: {e}")
            # 发生异常时切换回默认内容
            self.driver.switch_to.default_content()
            raise e

    def wait_until_visible(self, locator, timeout=10):
        """
        等待元素可见
        :param locator: 元素定位器，如 (By.ID, "element_id")
        :param timeout: 超时时间（秒）
        :return: 可见的元素
        """
        try:
            wait = WebDriverWait(self.driver, timeout)
            element = wait.until(EC.visibility_of_element_located(locator))
            log.info(f"元素已可见: {locator}")
            return element
        except TimeoutException:
            log.error(f"等待元素可见超时: {locator}")
            raise TimeoutException(f"无法在 {timeout} 秒内找到可见元素: {locator}")

    @allure.step('元素可点击')
    def element_clickable(self, by, sel, timeout=30):
        try:
            # https://www.cnblogs.com/an5456/p/11279879.html
            WebDriverWait(self.driver, timeout).until(expected_conditions.element_to_be_clickable((by, sel)))
            return True
        except Exception as e:
            log.error(f"已经到超时时间元素【{sel}】仍未加载出，不可点击，异常为:{e}")
            raise e

    @allure.step('元素可见')
    def element_visibility(self, drive, by, sel, timeout=30):
        try:
            # https://www.cnblogs.com/an5456/p/11279879.html
            WebDriverWait(drive, timeout).until(expected_conditions.visibility_of_element_located((by, sel)))
            return True
        except Exception as e:
            log.error(f"已经到超时时间元素【{sel}】仍未加载出，不可点击，异常为:{e}")
            raise e

    @allure.step('输入内容')
    def sel_send_keys(self, sel, value, timeout=10):
        """
        输入内容
        """
        try:
            WebDriverWait(self.driver, timeout).until(expected_conditions.element_to_be_clickable((sel))).clear()
            sleep(0.2)
            WebDriverWait(self.driver, timeout).until(expected_conditions.element_to_be_clickable((sel))).send_keys(
                value)
            sleep(0.2)
            selen = re.sub('[^\u4e00-\u9fa5]+', '', str(sel))
            if len(selen) > 0:
                log.info(f"点击,{selen}输入,{value}")
                return True
        except Exception as e:
            log.error(f"无法定位到该元素,{sel},异常为:\n{e}")
            raise e

    @allure.step('获取指定元素的text值')
    def get_text(self, els, timeout=10, mode=0):
        """获取指定元素的text值"""
        try:
            # 等待元素在页面上出现
            element = WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located((els)))
            if mode == 0:
                log.info(element.text)
                return element.text
            elif mode == 1:
                log.info(element.get_attribute('textContent'))
                return element.get_attribute('textContent')
        except Exception as e:
            print(f"错误：{e}")
            return None

    def allure_save_screenshot(self, name):
        """allure添加截图附件(使用Chrome自带截图)"""

        with open(self.chrom_save_screenshot(), "rb") as f:
            log.info('网页截图')
            allure.attach(f.read(), name=name, attachment_type=allure.attachment_type.JPG)

    @allure.step('chrome自带截图')
    def chrom_save_screenshot(self):
        """chrome自带截图"""
        try:
            img_dir = ALLURE_IMG_DIR
            str_time = str(time.time())[:10]
            img_file = ALLURE_IMG_DIR + f'\\tmp_chrom_save_screenshot{str_time}.jpg'
            if not os.path.isdir(img_dir):
                os.makedirs(img_dir)
                log.info(f'创建目录,{img_dir}')
                sleep(1)
                self.driver.save_screenshot(img_file)
                return img_file
        except Exception as e:
            log.error(f'截图发生异常:{e}')
            raise e

        @allure.step('鼠标右键点击')
        def right_click(self, locator, timeout=10):
            """
            鼠标右键点击元素
            :param locator: 元素定位器
            :param timeout: 超时时间
            """
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.element_to_be_clickable(locator)
                )
                actions = ActionChains(self.driver)
                actions.context_click(element).perform()
                log.info(f"右键点击元素: {locator}")
            except Exception as e:
                log.error(f"右键点击元素失败: {locator}, 异常: {e}")
                raise e

        @allure.step('鼠标拖拽操作')
        def drag_and_drop(self, source_locator, target_locator, timeout=10):
            """
            鼠标拖拽操作：从源元素拖拽到目标元素
            :param source_locator: 源元素定位器
            :param target_locator: 目标元素定位器
            :param timeout: 超时时间
            """
            try:
                source_element = WebDriverWait(self.driver, timeout).until(
                    EC.visibility_of_element_located(source_locator)
                )
                target_element = WebDriverWait(self.driver, timeout).until(
                    EC.visibility_of_element_located(target_locator)
                )
                actions = ActionChains(self.driver)
                actions.drag_and_drop(source_element, target_element).perform()
                log.info(f"拖拽元素 {source_locator} 到 {target_locator}")
            except Exception as e:
                log.error(f"拖拽操作失败: {source_locator} -> {target_locator}, 异常: {e}")
                raise e

        @allure.step('鼠标悬停')
        def hover(self, locator, timeout=10):
            """
            鼠标悬停在元素上
            :param locator: 元素定位器
            :param timeout: 超时时间
            """
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.visibility_of_element_located(locator)
                )
                actions = ActionChains(self.driver)
                actions.move_to_element(element).perform()
                log.info(f"鼠标悬停在元素上: {locator}")
            except Exception as e:
                log.error(f"鼠标悬停失败: {locator}, 异常: {e}")
                raise e

        @allure.step('鼠标双击')
        def double_click(self, locator, timeout=10):
            """
            鼠标双击元素
            :param locator: 元素定位器
            :param timeout: 超时时间
            """
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.element_to_be_clickable(locator)
                )
                actions = ActionChains(self.driver)
                actions.double_click(element).perform()
                log.info(f"双击元素: {locator}")
            except Exception as e:
                log.error(f"双击元素失败: {locator}, 异常: {e}")
                raise e

        @allure.step('键盘按键操作')
        def press_key(self, key, locator=None, timeout=10):
            """
            键盘按键操作
            :param key: 要按下的键（使用selenium的Keys类）
            :param locator: 元素定位器（可选，如果提供则在该元素上按键）
            :param timeout: 超时时间
            """
            try:
                actions = ActionChains(self.driver)
                if locator:
                    element = WebDriverWait(self.driver, timeout).until(
                        EC.element_to_be_clickable(locator)
                    )
                    actions.click(element).send_keys(key).perform()
                    log.info(f"在元素 {locator} 上按下键: {key}")
                else:
                    actions.send_keys(key).perform()
                    log.info(f"按下键: {key}")
            except Exception as e:
                log.error(f"按键操作失败: {key}, 异常: {e}")
                raise e

        @allure.step('组合键操作')
        def press_key_combination(self, *keys, locator=None, timeout=10):
            """
            组合键操作（如 Ctrl+C, Ctrl+V 等）
            :param keys: 要按下的键组合
            :param locator: 元素定位器（可选）
            :param timeout: 超时时间
            """
            try:
                actions = ActionChains(self.driver)
                if locator:
                    element = WebDriverWait(self.driver, timeout).until(
                        EC.element_to_be_clickable(locator)
                    )
                    actions.click(element).key_down(keys[0])
                    for key in keys[1:]:
                        actions.key_down(key)
                    for key in keys:
                        actions.key_up(key)
                    actions.perform()
                    log.info(f"在元素 {locator} 上按下组合键: {keys}")
                else:
                    actions.key_down(keys[0])
                    for key in keys[1:]:
                        actions.key_down(key)
                    for key in keys:
                        actions.key_up(key)
                    actions.perform()
                    log.info(f"按下组合键: {keys}")
            except Exception as e:
                log.error(f"组合键操作失败: {keys}, 异常: {e}")
                raise e

        @allure.step('输入并按回车')
        def send_keys_and_enter(self, locator, value, timeout=10):
            """
            在元素中输入内容并按回车键
            :param locator: 元素定位器
            :param value: 要输入的内容
            :param timeout: 超时时间
            """
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.element_to_be_clickable(locator)
                )
                element.clear()
                element.send_keys(value, Keys.ENTER)
                log.info(f"在元素 {locator} 中输入 '{value}' 并按回车")
            except Exception as e:
                log.error(f"输入并按回车操作失败: {locator}, 值: {value}, 异常: {e}")
                raise e

        @allure.step('选择下拉框选项(按value)')
        def select_by_value(self, locator, value, timeout=10):
            """
            根据value值选择下拉框选项
            :param locator: 下拉框元素定位器
            :param value: 选项的value值
            :param timeout: 超时时间
            """
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.presence_of_element_located(locator)
                )
                select = Select(element)
                select.select_by_value(value)
                log.info(f"选择下拉框 {locator} 的选项(value={value})")
            except Exception as e:
                log.error(f"选择下拉框选项失败: {locator}, value: {value}, 异常: {e}")
                raise e

        @allure.step('选择下拉框选项(按文本)')
        def select_by_visible_text(self, locator, text, timeout=10):
            """
            根据可见文本选择下拉框选项
            :param locator: 下拉框元素定位器
            :param text: 选项的可见文本
            :param timeout: 超时时间
            """
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.presence_of_element_located(locator)
                )
                select = Select(element)
                select.select_by_visible_text(text)
                log.info(f"选择下拉框 {locator} 的选项(text={text})")
            except Exception as e:
                log.error(f"选择下拉框选项失败: {locator}, text: {text}, 异常: {e}")
                raise e

        @allure.step('选择下拉框选项(按索引)')
        def select_by_index(self, locator, index, timeout=10):
            """
            根据索引选择下拉框选项（从0开始）
            :param locator: 下拉框元素定位器
            :param index: 选项的索引值
            :param timeout: 超时时间
            """
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.presence_of_element_located(locator)
                )
                select = Select(element)
                select.select_by_index(index)
                log.info(f"选择下拉框 {locator} 的选项(index={index})")
            except Exception as e:
                log.error(f"选择下拉框选项失败: {locator}, index: {index}, 异常: {e}")
                raise e

        @allure.step('获取下拉框所有选项')
        def get_select_options(self, locator, timeout=10):
            """
            获取下拉框所有选项
            :param locator: 下拉框元素定位器
            :param timeout: 超时时间
            :return: 所有选项的列表
            """
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.presence_of_element_located(locator)
                )
                select = Select(element)
                options = select.options
                option_texts = [option.text for option in options]
                log.info(f"获取下拉框 {locator} 的所有选项: {option_texts}")
                return option_texts
            except Exception as e:
                log.error(f"获取下拉框选项失败: {locator}, 异常: {e}")
                raise e

        @allure.step('获取下拉框当前选中项')
        def get_selected_option(self, locator, timeout=10):
            """
            获取下拉框当前选中的选项
            :param locator: 下拉框元素定位器
            :param timeout: 超时时间
            :return: 当前选中选项的文本
            """
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.presence_of_element_located(locator)
                )
                select = Select(element)
                selected_option = select.first_selected_option
                log.info(f"获取下拉框 {locator} 的当前选中项: {selected_option.text}")
                return selected_option.text
            except Exception as e:
                log.error(f"获取下拉框当前选中项失败: {locator}, 异常: {e}")
                raise e

        @allure.step('取消选择下拉框选项')
        def deselect_all(self, locator, timeout=10):
            """
            取消选择下拉框的所有选项（仅适用于多选下拉框）
            :param locator: 下拉框元素定位器
            :param timeout: 超时时间
            """
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.presence_of_element_located(locator)
                )
                select = Select(element)
                select.deselect_all()
                log.info(f"取消选择下拉框 {locator} 的所有选项")
            except Exception as e:
                log.error(f"取消选择下拉框选项失败: {locator}, 异常: {e}")
                raise e