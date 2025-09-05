import sqlite3

from common.log import log
from settings import ENV, DBSql


class MysqlAuto(object):
    def __init__(self):
        # 连接到sqlite3 数据库
        self.conn = sqlite3.connect(DBSql.sql_file)
        # 创建一个Cursor:
        self.cursor = self.conn.cursor()
        log.info(f'sqlite3数据库连接成功')

    def __del__(self):  # 对象资源被释放时触发，在对象即将被删除时的最后操作
        # 关闭Cursor
        self.cursor.close()
        # 提交事务
        self.conn.commit()
        # 关闭数据库连接
        self.conn.close()
        log.info('关闭数据路连接')

    def execute(self, sql_list):
        try:
            # 执行SQL语句列表
            res = []
            for i in sql_list:
                log.info(f'sql语句:{i}')
                self.cursor.execute(i)
                for row in self.cursor.fetchall():
                    log.info(row)
                    res.append(row)
            return res
        except Exception as e:
            log.error(f'执行数据库出现错误，异常为{e}')
            raise e


if __name__ == '__main__':
    """
    df_cart_cartinfo
    df_goods_goodsinfo
    df_goods_typeinfo
    df_order_orderdetailinfo
    df_order_orderinfo
    df_user_goodsbrowser
    df_user_userinfo
    """
    # sql='select * from df_order_orderinfo'
    # del_sql='DELETE FROM df_order_orderinfo;'
    # MysqlAuto.execute(DBSql.sql_list)
    # sql=['select * from df_cart_cartinfo']
    # order_id=MysqlAuto().execute(sql)
    # log.info(order_id)
    # log_info(len(order_id)) 
    db = MysqlAuto()
    db.execute(DBSql.sql_list)
