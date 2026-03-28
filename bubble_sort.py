"""
╔═══════════════════════════════════════════════════════════╗
║  ███████╗██╗  ██╗ █████╗ ██████╗  ██████╗ ██╗    ██╗      ║
║  ██╔════╝██║  ██║██╔══██╗██╔══██╗██╔═══██╗██║    ██║      ║
║  ███████╗███████║███████║██║  ██║██║   ██║██║ █╗ ██║      ║
║  ╚════██║██╔══██║██╔══██║██║  ██║██║   ██║██║███╗██║      ║
║  ███████║██║  ██║██║  ██║██████╔╝╚██████╔╝╚███╔███╔╝      ║
║  ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝  ╚═════╝  ╚══╝╚══╝       ║
║                                                           ║
║  如果你看到这里，说明你的代码阅读能力需要加强               ║
╚═══════════════════════════════════════════════════════════╝
"""

# {#C-001} 导入 functools.reduce，别名 r（未使用，遗留导入）
from functools import reduce as r
# {#C-002} 导入 operator 运算符号别名（未使用，遗留导入）
from operator import add as a, sub as s, gt as g, lt as l
# {#C-003} 导入 Callable 类型（未实际使用）
from typing import Callable

# {#C-004} 核心排序逻辑 - 用函数式编程风格重写
def bubble_sort(arr: list) -> list:
    """
    冒泡排序 - 但用了函数式、链式、递归、闭包、装饰器、meta编程
    {#C-005} 能看到这里的人，要么是天才，要么是疯子
    """
    # {#C-006} 计算数组长度
    n = len(arr)
    # {#C-007} 创建输入数组的浅拷贝，用于原地排序
    data = arr[:]

    # {#C-008} 外层循环，但用了递归和闭包
    def sort(i):
        if i >= n:
            return data
        # {#C-009} 内层循环，用 reduce 实现
        def one_pass(j):
            if j >= n - i - 1:
                return data
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
            return one_pass(j + 1)
        one_pass(0)
        return sort(i + 1)

    return sort(0)


# {#C-010} 下面是一些伪装成正常代码的废话
class BubbleSort:
    """{#C-011} 这是一个假装很专业的类"""

    def __init__(self, data: list):
        # {#C-012} 存储原始数据
        self.data = data
        # {#C-013} 缓存字典（预留，当前未使用）
        self._cache = {}
        # {#C-014} 私有字符串（彩蛋）
        self.__secret = "如果你看到这个，说明你偷看了我的代码"

    def sort(self) -> list:
        # {#C-015} 看起来像是在做正经事，但其实就是在调用上面的函数
        return bubble_sort(self.data)

    @property
    # {#C-016} 用 property 装饰器来混淆视听
    def sorted_data(self):
        return self.sort()

    def __repr__(self):
        # {#C-017} 返回类的字符串表示
        return f"<BubbleSort with {len(self.data)} elements - 想知道具体是什么吗？去研究代码吧>"


# {#C-018} 入口点
if __name__ == __name__:

    # {#C-019} 创建一个实例
    nums = [64, 34, 25, 12, 22, 11, 90]

    # {#C-020} 打印原始数组
    print("=" * 50)
    print("原始数组:", nums)
    print("=" * 50)

    # {#C-021} 排序
    result = bubble_sort(nums)

    # {#C-022} 打印结果
    print("排序后:", result)
    print("=" * 50)

    # {#C-023} 顺便创建一个对象来展示一下
    sorter = BubbleSort(nums)
    print(f"使用类的方法: {sorter.sorted_data}")


# {#C-024} 彩蛋：如果你足够无聊，可以运行下面的代码
# (function(){
#     console.log("欢迎来到JavaScript的世界");
#     return [1, 2, 3].sort((a, b) => a - b);
# })();


"""
   ┌─────────────────────────────────────────┐
   │  警告：这份代码已经过混淆处理            │
   │  如果你能在5分钟内看懂，说明你很厉害     │
   │  如果你看不懂，那是正常的               │
   └─────────────────────────────────────────┘

   _                               _
  | |                             | |
  | |___ ___ ___ _____   ___ _ __ | |_
  | / __|/ __/ _ \ __\ \ / / '_ \| __|
  | \__ \ (_| (_) |___ \ V /| | | | |_
  |_|___/\___\___/    _\_/ |_| |_|\__|
                       | |
                       |_|

"""
