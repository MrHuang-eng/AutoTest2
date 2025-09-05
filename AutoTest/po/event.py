import logging

import allure
from selenium.webdriver.common.by import By

from common.log import log
from settings import ENV


class Event:
    @staticmethod
    @allure.step('立即购买并点击提交订单')
    def event_submit_order(driver):
        """
        立即购买并点击提交订单
        :param driver:
        :return:
        """
        try:
            driver.get(ENV.url)
            driver.sel_click((By.XPATH, '//body/div[5]/div[2]/url[1]/li[]1/a[1]/img[1]'))
            driver.sel_click((By.XPATH, "//a[contains(text(),'立即购买')])[1]"))
            driver.sel_click((By.XPATH, "//a[contains(text(),'去结算')]"))
            driver.sel_click((By.XPATH, "//a[@id='order_btn']"))
        except Exception as e:
            log.error(f'立即购买并点击提交订单事件异常,为:{e}')
            raise e

    @staticmethod
    @allure.step('登录')
    def event_login(driver, username, password):
        """
        登录
        :param driver:
        :param username:
        :param password:
        :return:
        """
        try:
            driver.get(ENV.url)
            driver.sel_click((By.XPATH, "//a[contains(text(),'登录')]"), username)
            driver.sel_send_keys((By.XPATH, "//input[@placeholder='请输入密码’]"), password)
            driver.sel_click((By.XPATH, "//input[@value='登录']"))
        except Exception as e:
            log.error(f'登录异常,为:{e}')
            raise e

    @staticmethod
    @allure.step('注册')
    def event_register(driver, user_name, pwd, cpwd, email):
        """
        注册
        :param driver:
        :param user_name:
        :param pwd:
        :param cpwd:
        :param email:
        :return:
        """
        try:
            driver.get(ENV.url)
            driver.sel_click((By.XPATH,"//a[contains((text(),'注册')]"))
            driver.sel_send_keys((By.XPATH,"//input[@id='user_name']"),user_name)
            driver.sel_send_keys((By.XPATH,"//input[@id='pwd']"),pwd)
            driver.sel_send_keys((By.XPATH,"//input[@id='cpwd']"),cpwd)
            driver.sel_send_keys((By.XPATH,"//input[@id='email']"),email)
            driver.sel_click((By.XPATH,"//a[contains((text(),'注册')]"))
        except Exception as e :
            log.error(f'登陆异常，为,{e}')
            raise e

    @staticmethod
    @allure.step('新增收货地址')
    def add_address(driver,ushou='张三',uphone='18667678909',uyoubian='998989',uaddress='人民路10号'):
        """
        新增收货地址
        :param driver:
        :param ushou:
        :param uphone:
        :param uyoubian:
        :param uaddress:
        :return:
        """
        try:
            driver.get(ENV.url)
            driver.sel_click((By.XPATH, "//a[contains((text(),'用户中心')]"))
            driver.sel_click((By.XPATH, "//a[contains((text(),'收货地址')]"))
            driver.sel_send_keys((By.XPATH, "//input[@name='ushou']"), ushou)
            driver.sel_send_keys((By.XPATH, "//input[@id='uphone']"), uphone)
            driver.sel_send_keys((By.XPATH, "//input[@id='uyoubian']"), uyoubian)
            driver.sel_send_keys((By.XPATH, "//input[@id='uaddress']"), uaddress)
            driver.sel_click((By.XPATH, "//input[@value='修改地址']"))
        except Exception as e:
            log.error(f'登陆异常，为,{e}')
            raise e
    @staticmethod
    @allure.step('从购物车中去结算')
    def shopping_cart_go_to_settlement(driver):
        """
        从购物车中去结算
        :param driver:
        :return:
        """
        try:
            driver.get(ENV.url+'cart/')
            driver.sel_click((By.XPATH, "//a[contains((text(),'去结算')]"))
            driver.sel_click((By.XPATH, "//a[@id='order_btn']"))
        except Exception as e:
            log.error(f'登陆异常，为,{e}')
            raise e

    @staticmethod
    @allure.step('搜索商品')
    def event_search_key(driver,keyword):
        """
        搜索商品
        :param keyword:
        :param driver:
        :return:
        """
        try:
            # 定位搜索输入框并输入关键词
            search_input = (By.XPATH, "//input[@placeholder='请输入搜索关键词']")
            location=driver.sel_click(search_input)
            location.sel_send_keys(keyword)
            driver.sel_click((By.XPATH, "//a[contains((text(),'搜索')]"))
            # 等待搜索结果加载
            driver.wait_until_visible((By.XPATH, "//ul[@class='goods_type_list clearfix']"), timeout=10)
        except Exception as e:
            log.error(f'登陆异常，为,{e}')
            raise e