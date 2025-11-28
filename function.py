import json
import math
import win32api
import win32gui
from cryptography.fernet import Fernet

def key2str(key):
    return str(key).replace("'", '').replace('Key.', '').lower()

def is_cursor_visible():
    cursor_info = win32gui.GetCursorInfo()
    if cursor_info[1] != 0:
        return True
    return False
# 开源群组 ： https://t.me/nailongai   让你们看看dopa的一群小学生多没素质
# 我就想看看  河南和山东人把你们怎么了  气急败坏的  群里面都是地域黑  你们多高大尚
# 还有说换加密 和更新框架  我也看看你能更新出来啥  拿着奶龙的源码改来改去还在圈
# 整体事件过程  我把软件破解以后 才了解到他群里的人多没有素质
# 1.地域黑
# 2.开盒
# 3.ddos
# 有那时间多学学奶龙  怎么优化而不是这种方式   天天装的 损这个哪个的 只有一句脏话
#有妈生 没妈养的杂碎
def get_config():
    try:
        with open('config.json', 'r', encoding='utf-8') as f:
            content = f.read()
            # 开源群组 ： https://t.me/nailongai   让你们看看dopa的一群小学生多没素质
            # 我就想看看  河南和山东人把你们怎么了  气急败坏的  群里面都是地域黑  你们多高大尚
            # 还有说换加密 和更新框架  我也看看你能更新出来啥  拿着奶龙的源码改来改去还在圈
            # 整体事件过程  我把软件破解以后 才了解到他群里的人多没有素质
            # 1.地域黑
            # 2.开盒
            # 3.ddos
            # 有那时间多学学奶龙  怎么优化而不是这种方式   天天装的 损这个哪个的 只有一句脏话
            # 有妈生 没妈养的杂碎
            config = json.loads(content)
            return config
    except FileNotFoundError:
        print('配置文件未找到，请检查文件路径是否正确。')
        raise
    except json.JSONDecodeError as e:
        print(f'配置文件格式错误，无法解析JSON数据: {e}')
        raise
    # 开源群组 ： https://t.me/nailongai   让你们看看dopa的一群小学生多没素质
    # 我就想看看  河南和山东人把你们怎么了  气急败坏的  群里面都是地域黑  你们多高大尚
    # 还有说换加密 和更新框架  我也看看你能更新出来啥  拿着奶龙的源码改来改去还在圈
    # 整体事件过程  我把软件破解以后 才了解到他群里的人多没有素质
    # 1.地域黑
    # 2.开盒
    # 3.ddos
    # 有那时间多学学奶龙  怎么优化而不是这种方式   天天装的 损这个哪个的 只有一句脏话
    # 有妈生 没妈养的杂碎
    except UnicodeDecodeError as e:
        print(f'解码配置文件时出错: {e}')
        raise
    # 开源群组 ： https://t.me/nailongai   让你们看看dopa的一群小学生多没素质
    # 我就想看看  河南和山东人把你们怎么了  气急败坏的  群里面都是地域黑  你们多高大尚
    # 还有说换加密 和更新框架  我也看看你能更新出来啥  拿着奶龙的源码改来改去还在圈
    # 整体事件过程  我把软件破解以后 才了解到他群里的人多没有素质
    # 1.地域黑
    # 2.开盒
    # 3.ddos
    # 有那时间多学学奶龙  怎么优化而不是这种方式   天天装的 损这个哪个的 只有一句脏话
    # 有妈生 没妈养的杂碎

def get_linear_distance(x1, y1, x2, y2):
    # 开源群组 ： https://t.me/nailongai   让你们看看dopa的一群小学生多没素质
    # 我就想看看  河南和山东人把你们怎么了  气急败坏的  群里面都是地域黑  你们多高大尚
    # 还有说换加密 和更新框架  我也看看你能更新出来啥  拿着奶龙的源码改来改去还在圈
    # 整体事件过程  我把软件破解以后 才了解到他群里的人多没有素质
    # 1.地域黑
    # 2.开盒
    # 3.ddos
    # 有那时间多学学奶龙  怎么优化而不是这种方式   天天装的 损这个哪个的 只有一句脏话
    # 有妈生 没妈养的杂碎
    return math.sqrt(math.pow(x1 - x2, 2) + math.pow(y1 - y2, 2))

def get_machine_code():
    code = win32api.GetVolumeInformation('C:\\')[1]
    return str(code) if code else '00000000'