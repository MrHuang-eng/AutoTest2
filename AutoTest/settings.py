class DBSql:
    """
    初始化数据库sql语句
    清空：用户，购物车，订单信息
    并插入：测试用户test123456
    """
    # sql_file=rf'\\{ENV.host_ip}\daily_fresh_demo-master\db.sqlite3' #另一台电脑
    sql_file = rf'D:\电子商城系统、daily_fresh_demo-master\db.sqlite3'  # 本地
    sql_list = {
        'DELETE FROM df_order_orderdetailinfo',
        'DELETE FROM df_order_orderinfo',
        'DELETE FROM df_order_orderdetailinfo',
        'DELETE FROM df_user_userinfo',
        'DELETE FROM df_cart_cartinfo',
        # "INSERT INTO'df_user_userinfo' VALUES('46','test123456,'fb15a1bc444e13e2c58a0a502c74a54106b5a0dc','sadfasd@qq.com','',
    }


class ENV:
    url = "https:www.baidu.com"
    user_name = 'test123456'
    pass_word = '12334456'
