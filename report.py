"""Shared protocol, test catalogue and validation. Python 3.9+."""
import datetime as dt
import json
import uuid

VERSION = '1.0.0'
PROTOCOL = 1
STATUSES = ('PASS', 'FAIL', 'SKIP', 'MANUAL', 'ERROR', 'RUNNING')
CATALOG = [
 ('system','系统与核心板','启动、内核、CPU、内存、存储及设备树'),
 ('power','电源','9–36V输入、5V/3.3V/3.8V及外部万用表记录'),
 ('lan1','LAN1 / RMII0','YT8512H PHY地址1、链路、Ping、吞吐'),
 ('lan2','LAN2 / RMII1','YT8512H PHY地址2、链路、Ping、吞吐'),
 ('lan3','LAN3 / USB','LAN9514i内置百兆网卡'),
 ('usb','USB枚举与拓扑','Hub、4G、Wi-Fi、USB-A1/2'),
 ('usb_a1','USB-A1读写','Hub Port4，可移动U盘读写'),
 ('usb_a2','USB-A2读写','Hub Port5，可移动U盘读写'),
 ('usb_c','USB-C OTG','USB0、ADB/gadget/fastboot枚举及供电'),
 ('wifi','Wi-Fi','E103-RTL8811CU、2.4/5GHz、扫描及联网'),
 ('modem','4G / EC801E','USB、SIM、AT、注册、信号和数据链路'),
 ('rs232_1','RS232-1','UART1、DB9公头、收发与回环'),
 ('rs232_2','RS232-2','UART2、DB9公头、收发与回环'),
 ('rs485_1','RS485-1','UART3、半双工、方向控制与回环'),
 ('rs485_2','RS485-2','UART4、半双工、方向控制与回环'),
 ('sd','MicroSD','卡检测、容量、挂载、读写校验'),
 ('rtc','RTC / CR1220','BM8563、时钟、低电压标志及掉电保持'),
 ('gpio','10路GPIO','J1101、输入、输出及外部回环'),
 ('led','状态LED','SYS、四路串口、Wi-Fi/LAN和电源灯'),
 ('diagnostics','系统诊断','dmesg、USB/网络错误、温度及日志'),
]
CATALOG_MAP = {a: {'id':a,'name':b,'description':c} for a,b,c in CATALOG}

def utcnow():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')

def result(test, status, message, details=None, measurements=None):
    if status not in STATUSES: raise ValueError('invalid status')
    return {'id':str(uuid.uuid4()), 'test':test, 'status':status,
            'message':str(message), 'details':details or {},
            'measurements':measurements or {}, 'time':utcnow()}


def bounded_int(value, lo, hi, name='数值'):
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(name + '不是整数')
    n = int(value)
    if not lo <= n <= hi:
        raise ValueError(f'{name}必须在{lo}–{hi}之间')
    return n


if __name__ == '__main__':
    report = [result(key, 'MANUAL', label, {'check': description})
              for key, label, description in CATALOG]
    print(json.dumps(report, ensure_ascii=False, indent=2))
