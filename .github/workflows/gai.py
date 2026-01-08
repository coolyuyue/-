import datetime
from typing import Dict, List, Optional

# ===================== 配置区（可自定义） =====================
WEEKLY_PLAN: Dict[int, Dict[str, str | List[tuple]]] = {
    0: {  # 周一
        "day_name": "周一｜阅读启动日",
        "tasks": [
            ("词汇", "20 分钟：新词 + 旧词复习"),
            ("阅读", "40 分钟：不查词先完整读完"),
            ("听力", "20 分钟：TED / BBC 泛听"),
            ("输出", "10 分钟：英文 3 句阅读总结"),
        ],
    },
    1: {  # 周二
        "day_name": "周二｜阅读 + 词汇巩固日",
        "tasks": [
            ("词汇", "20 分钟：重点复习模糊的单词"),
            ("阅读", "50 分钟：允许查 5–8 个核心词"),
            ("听力", "15 分钟：重复周一的听力材料"),
            ("输出", "15 分钟：用英文回答1个阅读相关问题"),
        ],
    },
    2: {  # 周三
        "day_name": "周三｜轻量恢复日",
        "tasks": [
            ("词汇", "15 分钟：随意翻阅单词本"),
            ("泛读", "25 分钟：教育 / AI 主题英文短文"),
            ("听力", "20 分钟：只听不做笔记/输出"),
        ],
    },
    3: {  # 周四
        "day_name": "周四｜阅读提速日",
        "tasks": [
            ("词汇", "15 分钟：快速过高频词"),
            ("限时阅读", "40 分钟：20 分钟 / 篇，练速度"),
            ("精读", "30 分钟：分析段落功能 + 作者态度"),
            ("输出", "15 分钟：The author argues that... 仿写"),
        ],
    },
    4: {  # 周五
        "day_name": "周五｜写作意识日",
        "tasks": [
            ("词汇", "15 分钟：积累写作替换词"),
            ("范文拆解", "30 分钟：分析文章结构/逻辑"),
            ("仿写", "20 分钟：3–5 句范文句式仿写"),
            ("听力", "15 分钟：日常对话类材料"),
        ],
    },
    5: {  # 周六
        "day_name": "周六｜真题 / 学术感受日",
        "tasks": [
            ("阅读", "60 分钟：真题或学术类英文文章"),
            ("输出", "20 分钟：用英文总结本周学习收获"),
            ("自由英语", "可选：看英文视频 / 听播客"),
        ],
    },
    6: {  # 周日
        "day_name": "周日｜复盘 + 放松日",
        "tasks": [
            ("复盘", "15 分钟：记录本周最顺/最卡的环节"),
            ("放松英语", "随意接触（看剧/听歌），不刻意学习"),
        ],
    },
}
# ===================== 功能函数区 =====================

def get_weekday(date: Optional[datetime.date] = None) -> int:
    """
    获取指定日期的星期数（周一=0，周日=6），默认获取当天日期
    
    Args:
        date: 指定日期，None则取当前系统日期
    
    Returns:
        int: 星期数字（0-6）
    """
    if date is None:
        date = datetime.date.today()
    return date.weekday()

def get_plan_by_weekday(weekday: int) -> Dict[str, str | List[tuple]]:
    """
    根据星期数获取对应的学习计划，增加容错处理
    
    Args:
        weekday: 星期数字（0-6）
    
    Returns:
        Dict: 对应日期的学习计划
    
    Raises:
        ValueError: 星期数不在0-6范围内时抛出异常
    """
    if weekday not in WEEKLY_PLAN:
        raise ValueError(f"星期数必须是0-6（周一=0），你输入的是：{weekday}")
    return WEEKLY_PLAN[weekday]

def print_weekly_plan(date: Optional[datetime.date] = None) -> None:
    """
    格式化输出指定日期的英语学习计划
    
    Args:
        date: 指定日期，None则输出当天计划
    """
    # 获取日期和对应计划
    target_date = date or datetime.date.today()
    weekday = get_weekday(target_date)
    plan = get_plan_by_weekday(weekday)
    
    # 美化输出
    print("\n" + "=" * 50)
    print(f"📅 日期：{target_date.strftime('%Y年%m月%d日')} | {plan['day_name']}")
    print("=" * 50)
    print("📌 今日英语学习任务：\n")
    
    # 遍历输出任务（带序号）
    for idx, (task_type, task_detail) in enumerate(plan["tasks"], 1):
        print(f"  [{idx}] {task_type.ljust(8)} —— {task_detail}")
    
    # 鼓励语
    print("\n💡 学习提醒：")
    print("  ✅ 哪怕只完成一半，也算今天赢了")
    print("  ✅ 英语不需要完美，只需要持续")
    print("=" * 50 + "\n")

def parse_custom_date(date_str: str) -> datetime.date:
    """
    解析用户输入的日期字符串（格式：YYYY-MM-DD）为date对象
    
    Args:
        date_str: 日期字符串，如"2026-01-08"
    
    Returns:
        datetime.date: 解析后的日期对象
    
    Raises:
        ValueError: 日期格式错误时抛出异常
    """
    try:
        return datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError(f"日期格式错误！请输入 YYYY-MM-DD 格式，比如：2026-01-08")

# ===================== 主程序入口 =====================
def main():
    import sys
    # 支持命令行传参指定日期（如：python english_weekly_plan.py 2026-01-09）
    if len(sys.argv) == 2:
        try:
            custom_date = parse_custom_date(sys.argv[1])
            print_weekly_plan(custom_date)
        except ValueError as e:
            print(f"❌ 错误：{e}")
            print("💡 用法示例：python english_weekly_plan.py 2026-01-09")
    else:
        # 无参数时输出当天计划
        print_weekly_plan()

if __name__ == "__main__":
    main()
