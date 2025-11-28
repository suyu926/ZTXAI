# -*- coding: utf-8 -*-
import ctypes
from ctypes import *
import time
from queue import Queue
import _ctypes
import _queue
from threading import Thread
import cv2
import bettercam
import win32api
import win32con
import win32gui
from pynput import keyboard, mouse
from function import *
from infer_class import *
import onnxruntime as rt
from infer_function import *
from function import *
import json
import math
import win32gui
from cryptography.fernet import Fernet
import cv2
import numpy as np
import requests
import os
import random
import string
import kmNet
from dearpygui import dearpygui as dpg
import scipy
import filterpy
from scipy.optimize import linear_sum_assignment
from filterpy.kalman import KalmanFilter
from SimpleDeepSORT import SimpleDeepSORT
import base64
import websocket
from concurrent.futures import ThreadPoolExecutor
import pyclick
from pyclick import HumanCurve
import pydirectinput
import serial
import serial.tools.list_ports
from core import *
from remote_config import init_remote_config, is_remote_config_loaded
import sys
import traceback


def global_exception_hook(exctype, value, tb):
    """
    全局异常钩子，用于捕获所有未处理的异常。
    """
    # 将详细的异常信息写入日志文件
    with open('error_log.txt', 'a', encoding='utf-8') as f:
        f.write(f"[全局异常] {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(''.join(traceback.format_exception(exctype, value, tb)))
        f.write('\n')
    # 向用户显示友好的错误提示
    print('程序发生未捕获异常，详细信息已写入 error_log.txt。请将该文件反馈给开发者。')

# 设置自定义的全局异常处理器
sys.excepthook = global_exception_hook

def handle_tensorrt_error():
    """
    处理与TensorRT相关的导入或初始化错误。
    """
    # 在控制台打印详细的指导信息
    print('\n==================================================')
    print('检测到TensorRT相关错误，但程序会继续使用ONNX推理运行')
    print('如果您想使用TensorRT加速，请安装以下组件：')
    print('1. CUDA Toolkit')
    print('2. cuDNN')
    print('3. TensorRT')
    print('4. 具体配置教程查看:https://www.yuque.com/huiyestudio/dqrld3/rislyof9zegdfira')
    print('==================================================\n')
    
    # 将错误信息记录到文件中
    with open('tensorrt_error.txt', 'a', encoding='utf-8') as f:
        f.write(f"[TensorRT未安装] {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write('程序将使用ONNX推理继续运行\n\n')

# 主程序入口


if __name__ == '__main__':
    valorant_instance = None
    try:
        try:
            if not init_remote_config():
                print('远程配置初始化失败，程序退出')
                input('按回车键退出...')
                sys.exit(1)
            print('远程配置初始化成功，正在启动程序...')
            try:
                # 尝试启动主程序
                valorant_instance = Valorant()
                valorant_instance.start()
            except ImportError as e:
                # 捕获导入错误，特别是与TensorRT相关的
                error_str = str(e).lower()
                if 'tensorrt' in error_str or 'cuda' in error_str or 'nvinfer' in error_str:
                    handle_tensorrt_error()
                    valorant_instance = Valorant()
                    valorant_instance.start()
                else:
                    raise
            except OSError as e:
                # 捕获操作系统错误，也可能是由GPU库缺失引起
                error_str = str(e).lower()
                # 开源群组 ： https://t.me/nailongai   让你们看看dopa的一群小学生多没素质
                # 我就想看看  河南和山东人把你们怎么了  气急败坏的  群里面都是地域黑  你们多高大尚
                # 还有说换加密 和更新框架  我也看看你能更新出来啥  拿着奶龙的源码改来改去还在圈
                # 整体事件过程  我把软件破解以后 才了解到他群里的人多没有素质
                # 1.地域黑
                # 2.开盒
                # 3.ddos
                # 有那时间多学学奶龙  怎么优化而不是这种方式   天天装的 损这个哪个的 只有一句脏话
                # 有妈生 没妈养的杂碎
                if 'nvinfer' in error_str or 'cudnn' in error_str or 'cuda' in error_str:
                    handle_tensorrt_error()
                    valorant_instance = Valorant()
                    valorant_instance.start()
                else:
                    raise
        except Exception as e:
            # 捕获所有其他启动过程中的异常
            with open('error_log.txt', 'w', encoding='utf-8') as f:
                f.write(traceback.format_exc())
            print('程序发生错误，详细信息已写入 error_log.txt。请将该文件反馈给开发者。')
            input('按回车键退出...')
    finally:
        # 确保程序退出时执行资源清理
        if valorant_instance is not None:
            try:
                # 开源群组 ： https://t.me/nailongai   让你们看看dopa的一群小学生多没素质
                # 我就想看看  河南和山东人把你们怎么了  气急败坏的  群里面都是地域黑  你们多高大尚
                # 还有说换加密 和更新框架  我也看看你能更新出来啥  拿着奶龙的源码改来改去还在圈
                # 整体事件过程  我把软件破解以后 才了解到他群里的人多没有素质
                # 1.地域黑
                # 2.开盒
                # 3.ddos
                # 有那时间多学学奶龙  怎么优化而不是这种方式   天天装的 损这个哪个的 只有一句脏话
                # 有妈生 没妈养的杂碎
                print('正在清理程序资源...')
                valorant_instance._secure_cleanup()
                print('程序资源清理完成')
            except Exception as e:
                # 处理清理过程中可能发生的异常
                print(f"清理程序资源时出错: {e}")
                with open('error_log.txt', 'a', encoding='utf-8') as f:
                    f.write(f"[资源清理异常] {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write(f"清理错误: {str(e)}\n")
                    f.write(traceback.format_exc())
                    f.write('\n')