"""
小车端主控程序入口
"""
import time

def main():
    print("WATER-WALLE 小车启动中...")
    try:
        while True:
            print("小车巡航中...")
            time.sleep(1)
    except KeyboardInterrupt:
        print("小车停止")

if __name__ == "__main__":
    main()
