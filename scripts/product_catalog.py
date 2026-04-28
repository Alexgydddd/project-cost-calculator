#!/usr/bin/env python3
"""
产品货架管理脚本
管理产品功能和状态信息
"""

import json
from typing import Dict, List


class ProductCatalog:
    """产品目录类"""

    def __init__(self):
        # 产品货架数据
        self.product_catalog = {
            "车舱（传统）": {
                "DMS": {
                    "全功能DMS": {
                        "description": "1.DMS全功能，包含：驾驶员疲劳/分心/注视区域/抽烟/喝水/打电话/驾驶员离岗/face id/驾驶员属性功能\n2.场景:面向定制化需求较高客户,根据客户需求功能,提供原子能力搭配组合售卖",
                        "status": "可量产",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": "2026/1/1"
                    },
                    "简易版DMS": {
                        "description": "1.DMS全功能中的一些基础功能，例如：对驾驶员疲劳/分心/face id状态进行检测，接入车控信号对DMS报警信号进行启动/抑制/消除处理\n2.场景：面向国内客户的国内车型，对于法规要求较低，只为满足L2强制标准，无其他交互需求",
                        "status": "可量产",
                        "baseline": {"mature": 150, "new": 500},
                        "release_date": "2026/1/1"
                    },
                    "ENCAP版DMS": {
                        "description": "1.对驾驶员困倦/微睡眠/睡眠/无响应/长时分心/短时分心/phone use/系统降级状态进行检测，接入车控信号对DMS报警信号进行启动/抑制/消除处理\n2.场景：面向出海客户（欧盟以及澳新等），满足DDAW/ADDW强制标准和ENCAP2026五星要求\n备注：需ENCAP法规认证，额外投入去做很多文档、协助客户过法规",
                        "status": "可量产",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": "2026/6/30"
                    }
                },
                "DOMS": {
                    "DOMS": {
                        "description": "1.驾驶员疲劳/分心/注视区域/抽烟/喝水/打电话/驾驶员离岗/face id功能\n2.乘员oop/安全带佩戴/表情识别/属性识别/座椅占用/儿童座椅识别/遗留物识别/乘员睡眠检测/全舱face id功能",
                        "status": "可量产",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": "2026/1/1"
                    }
                },
                "OMS": {
                    "基础检测OMS": {
                        "description": "1.遗留物SDK，例如：1）猫狗检测；2）手机、钱包检测\n2.情绪识别SDK，例如情绪三分类：正向、负向、平静\n3.人脸属性SDK，例如：年龄/性别/口罩/墨镜\n4.全舱记忆 SDK，例如：全舱人脸识别\n5.安全带检测SDK，例如：乘员是否系安全带\n6.睡眠SDK，例如：乘员睡眠检测\n7.安全座椅SDK，例如：后排儿童安全座椅检测\n8.危险行为SDK，例如：喝水、抽烟、打电话检测\n9.乘员异常行为SDK，例如：乘员头、手伸出窗外\n10.手势识别1.0/2D手势\n-静态手势识别  SDK，支持通过静态手势进行手势快捷操控，拟人化交互等.（如全舱静音，功能确认、拍照、猜拳游戏，收藏音乐等）\n11.手势识别2.0/2D手势，动态手势识别SDK，支持通过动态手势进行手势快捷操控。（如切换视频、切歌、音量调节等）",
                        "status": "可量产",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": "2026/1/1"
                    },
                    "ENCAP版OMS": {
                        "description": "1.ENCAP基础SDK，例如：安全带错系、OOP、反向儿童安全座椅、身材分类\n2.ENCAP扩展SDK，例如：乘员占位、CPD（此部分客户用毫米波雷达实现居多）\n备注：需ENCAP法规认证，额外投入去做很多文档、协助客户过法规",
                        "status": "可量产",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": "2026/9/30"
                    }
                },
                "哨兵": {
                    "哨兵1.0": {
                        "description": "1.目标检测SDK，例如：1）行人/车辆/动物检测；2）行人Track ID跨摄像头跟踪\n2.震动SDK，例如：震动检测",
                        "status": "可量产",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": "2026/4/30"
                    },
                    "哨兵1.0 Pro": {
                        "description": "1.暗光增强SDK，例如：弱光/无光亮度增强\n2.低功耗SDK，例如：低电耗算法长续航",
                        "status": "规划中",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": ""
                    },
                    "哨兵2.0": {
                        "description": "1. 1.8B哨兵Agent，例如：1）事件分类（风险行为识别）；2）风险事件总结；3）环境检测主动推荐（主动风险上报）\n2. 8B哨兵Agent，同1.8B哨兵Agent\n3. 8B哨兵Agent，车主安全月报\n备注：哨兵Agent同哨兵2.0，统一用 哨兵2.0 的叫法",
                        "status": "1&2 可demo\n3 规划中",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": ""
                    }
                },
                "健康": {
                    "健康检测 SDK/APK": {
                        "description": "1.身体指标检测SDK，例如：心率，呼吸频率，血氧，心率变异性的检测\n2.硬件+体温检测SDK，例如：通过新增硬件进行体温的检测\n3.咳嗽打喷嚏检测多模SDK，例如：基于声音以及图像进行咳嗽和打喷嚏的症状检测\n4.路怒检测多模SDK，例如：基于车外情况，语音检测，情绪检测，身体指标以及车辆信号进行多模态路怒检测",
                        "status": "1 可量产\n2&3&4 规划中",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": "2026/4/30"
                    },
                    "大医API": {
                        "description": "大医API，支持症状问诊，药物查询，生活运动建议，健康报告生成等功能",
                        "status": "可量产",
                        "baseline": {"mature": 100, "new": 150},
                        "release_date": "2026/1/1"
                    },
                    "健康Agent": {
                        "description": "1.日常场景健康服务Agent，日常场景包含：上班场景，下班场景，加班场景以及家庭出游场景等。基于这些场景提供主动健康服务\n2.紧急场景健康服务Agent，驾驶失能+健康结合场景，综合判断失能等级\n3.其他场景健康服务Agent，其他场景：长时间驾驶场景，特殊人群（孕妇老人等）上车场景等。基于不同的场景提供主动健康服务\n4.基于用户画像和健康监测场景识别，自动判断需要提供健康服务的流程给用户，并依次执行主动的健康咨询服务",
                        "status": "1&2 可demo\n3 规划中\n4 Demo优化中",
                        "baseline": {"mature": 0, "new": 500},
                        "release_date": ""
                    }
                },
                "失能": {
                    "失能1.0（标配）": {
                        "description": "基于策略算法SDK，失能姿态检测（满足基本法规要求）——低头/头部侧歪/身体侧歪/身体侧倾/虾弓身/后仰",
                        "status": "可Demo",
                        "baseline": {"mature": 0, "new": 0},
                        "release_date": ""
                    },
                    "失能1.0（升级）": {
                        "description": "小模型推理SDK，失能姿态检测——低头/头部侧歪/身体侧歪/身体侧倾/虾弓身/后仰/手捂心脏",
                        "status": "可Demo",
                        "baseline": {"mature": 0, "new": 0},
                        "release_date": ""
                    },
                    "失能2.0": {
                        "description": "8B多模SDK，例如：1）失能姿态检测——解决更多难定义Cornercase；2）失能状态描述；3）失能状态预测",
                        "status": "规划中",
                        "baseline": {"mature": 0, "new": 500},
                        "release_date": ""
                    }
                },
                "Agent": {
                    "儿童关怀Agent": {
                        "description": "基于儿童识别、危险行为、睡着及哭闹状态，主动提供智能儿童锁调节、安全提醒、音量调节及儿童音视频资源推荐。",
                        "status": "Demo优化中",
                        "baseline": {"mature": 0, "new": 0},
                        "release_date": ""
                    },
                    "智能寻车Agent": {
                        "description": "识别车辆停车位置信息、车库付款二维码信息，辅助用户高效寻车，并快捷完成支付。",
                        "status": "Demo优化中",
                        "baseline": {"mature": 0, "new": 0},
                        "release_date": ""
                    },
                    "道路识别Agent": {
                        "description": "基于道路类型识别，自适应切换驾驶模式，如雪地模式、越野模式。",
                        "status": "规划中",
                        "baseline": {"mature": 0, "new": 0},
                        "release_date": ""
                    },
                    "智能车控Agent": {
                        "description": "基于车内外环境、乘员状态自适应调节车辆控制，如空调控制、氛围灯控制、后备箱开启等",
                        "status": "规划中",
                        "baseline": {"mature": 0, "new": 0},
                        "release_date": ""
                    },
                    "其他Agent": {
                        "description": "例如：吉利LEVC，不在上述货架中的Agent，暂时归到其他Agen",
                        "status": "可量产",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": "2026/1/1"
                    }
                },
                "3D Gaze": {
                    "3D Gaze SDK": {
                        "description": "对驾驶员视线结果进行解析，输出高精度实时视线向量结果",
                        "status": "Demo优化中",
                        "baseline": {"mature": 0, "new": 0},
                        "release_date": ""
                    },
                    "视线回溯 APP": {
                        "description": "将驾驶员视线在外部环境中的落点显示在dvr图像中，在紧急情况触发时，记录事件发生前后的带有视线落点的视频",
                        "status": "Demo优化中",
                        "baseline": {"mature": 0, "new": 0},
                        "release_date": ""
                    },
                    "多模问答 APP": {
                        "description": "驾驶员看向某物体后通过语音对大模型进行提问，大模型结合驾驶员视线目标和提问语言进行回答",
                        "status": "Demo优化中",
                        "baseline": {"mature": 0, "new": 0},
                        "release_date": ""
                    }
                },
                "手势识别": {
                    "3D手势": {
                        "description": "3D手势\n-动态微手势识别 (可实时连续输出手势的3D信息），支持通过动态微手势实现，交互实现 鼠标级隔空控屏操作。例如：1）动态微手势单击功能实现对目标的点击隔空操作；2）捏合/拖拽等相关手势实现对目标的隔空复杂操作（具备实时性的延续手势，如实时拖动进度条等）",
                        "status": "可量产",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": "2026/5/30"
                    }
                },
                "3D 数字人": {
                    "虚拟伴侣 avatar 1.0（基础功能）": {
                        "description": "1.3D Avatar 模型（Avatar 形象定制），3D avatar形象定制，支持不同风格的数字人形象avatar （如迪士尼卡通风格、二次元风格等）\n2.STA (唇形匹配)，数字人语音播报时，数字人口型实时同步匹配。（支持多语种的实时口型匹配）\n3.美术资产（动画、服化道），例如：1）用于数字人更换服装/道具/配饰等素材；2）用于座舱场景的各类数字人动作动画（如座舱 语音交互场景、听歌场景、导航场景等场景动画）",
                        "status": "可量产",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": "2026/1/1"
                    },
                    "虚拟伴侣 avatar 2.0（增值功能）": {
                        "description": "1.PTA (自动捏脸) ，用户可拍摄或上传照片，自动生成和用户具备相似度和美观度的 3D Avatar形象\n2.多模态交互 (猜拳游戏)，结合手势等多模态感知能力，用户可与 数字人进行猜拳游戏等多模交互。",
                        "status": "可量产",
                        "baseline": {"mature": 250, "new": 500},
                        "release_date": "2026/1/1"
                    }
                },
                "Face ID": {
                    "Face ID 舱外": {
                        "description": "人脸开车门TOF",
                        "status": "可量产",
                        "baseline": {"mature": 0, "new": 0},
                        "release_date": ""
                    },
                    "Face ID 舱内": {
                        "description": "一般在DMS全功能里，除非没有DMS只单独做Face ID，再做拆分",
                        "status": "可量产",
                        "baseline": {"mature": 0, "new": 0},
                        "release_date": ""
                    }
                }
            }
        }

        # 状态映射
        self.status_mapping = {
            "可量产": "production",
            "规划中": "planning",
            "可Demo": "demo",
            "Demo优化中": "demo_optimizing"
        }

    def search_product(self, keyword: str) -> List[Dict]:
        """
        搜索产品

        Args:
            keyword: 搜索关键词

        Returns:
            匹配的产品列表
        """
        results = []
        keyword_lower = keyword.lower()

        for product_line, categories in self.product_catalog.items():
            for category, products in categories.items():
                for product_name, info in products.items():
                    if (keyword_lower in product_name.lower() or
                        keyword_lower in info["description"].lower() or
                        keyword_lower in category.lower()):
                        results.append({
                            "product_line": product_line,
                            "category": category,
                            "name": product_name,
                            **info
                        })

        return results

    def get_products_by_status(self, status: str) -> List[Dict]:
        """
        按状态获取产品

        Args:
            status: 产品状态

        Returns:
            符合状态的产品列表
        """
        results = []

        for product_line, categories in self.product_catalog.items():
            for category, products in categories.items():
                for product_name, info in products.items():
                    if status in info["status"]:
                        results.append({
                            "product_line": product_line,
                            "category": category,
                            "name": product_name,
                            **info
                        })

        return results

    def get_products_by_category(self, category: str) -> List[Dict]:
        """
        按类别获取产品

        Args:
            category: 产品类别

        Returns:
            该类别的产品列表
        """
        results = []

        for product_line, categories in self.product_catalog.items():
            if category in categories:
                for product_name, info in categories[category].items():
                    results.append({
                        "product_line": product_line,
                        "category": category,
                        "name": product_name,
                        **info
                    })

        return results

    def display_product(self, product: Dict):
        """
        显示单个产品信息

        Args:
            product: 产品字典
        """
        print(f"\n{'='*60}")
        print(f"产品线: {product['product_line']}")
        print(f"产品类别: {product['category']}")
        print(f"产品名称: {product['name']}")
        print(f"状态: {product['status']}")
        if product["release_date"]:
            print(f"发布时间: {product['release_date']}")
        print(f"基线成本 - 成熟产品: {product['baseline']['mature']}K")
        print(f"基线成本 - 新产品: {product['baseline']['new']}K")
        print(f"功能描述:")
        print(product["description"])
        print(f"{'='*60}")

    def list_all_products(self):
        """列出所有产品"""
        count = 0
        for product_line, categories in self.product_catalog.items():
            print(f"\n【{product_line}】")
            for category, products in categories.items():
                print(f"\n  ├── {category}")
                for product_name, info in products.items():
                    status_badge = self._get_status_badge(info["status"])
                    print(f"  │   ├── {product_name} {status_badge}")
                    count += 1
        print(f"\n总计: {count} 个产品")

    def _get_status_badge(self, status: str) -> str:
        """获取状态徽章"""
        badge_map = {
            "可量产": "✅ 可量产",
            "规划中": "📋 规划中",
            "可Demo": "🔧 可Demo",
            "Demo优化中": "⚙️ Demo优化中"
        }
        return badge_map.get(status, status)

    def export_catalog(self, filename: str = "product_catalog.json"):
        """
        导出产品目录到文件

        Args:
            filename: 文件名
        """
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.product_catalog, f, ensure_ascii=False, indent=2)
        print(f"产品目录已导出到: {filename}")

    def import_catalog(self, filename: str):
        """
        从文件导入产品目录

        Args:
            filename: 文件名
        """
        try:
            with open(filename, "r", encoding="utf-8") as f:
                self.product_catalog = json.load(f)
            print(f"产品目录已从 {filename} 导入")
        except FileNotFoundError:
            print(f"文件 {filename} 不存在")
        except json.JSONDecodeError:
            print(f"文件 {filename} 格式错误")


def main():
    """主函数 - 交互式产品查询"""
    catalog = ProductCatalog()

    while True:
        print("\n=== 产品货架管理 ===")
        print("1. 搜索产品")
        print("2. 按状态查看产品")
        print("3. 按类别查看产品")
        print("4. 列出所有产品")
        print("5. 导出产品目录")
        print("0. 退出")

        choice = input("请选择操作: ")

        if choice == "0":
            break

        elif choice == "1":
            keyword = input("请输入搜索关键词: ")
            results = catalog.search_product(keyword)
            if results:
                print(f"\n搜索结果 (共{len(results)}项):")
                for i, product in enumerate(results, 1):
                    print(f"{i}. {product['product_line']} > {product['category']} > {product['name']}")
                choice2 = input("\n查看详情? (输入序号，直接回车返回): ")
                if choice2.isdigit() and 1 <= int(choice2) <= len(results):
                    catalog.display_product(results[int(choice2)-1])
            else:
                print("未找到匹配的产品")

        elif choice == "2":
            print("\n可选状态:")
            print("1. 可量产")
            print("2. 规划中")
            print("3. 可Demo")
            print("4. Demo优化中")
            status_choice = input("请选择状态: ")
            status_map = {"1": "可量产", "2": "规划中", "3": "可Demo", "4": "Demo优化中"}
            status = status_map.get(status_choice)
            if status:
                results = catalog.get_products_by_status(status)
                if results:
                    print(f"\n{status}产品列表 (共{len(results)}项):")
                    for product in results:
                        print(f"- {product['product_line']} > {product['category']} > {product['name']}")
                else:
                    print(f"没有找到{status}的产品")

        elif choice == "3":
            print("\n可选类别:")
            categories = []
            for product_line, categories_dict in catalog.product_catalog.items():
                categories.extend(categories_dict.keys())
            for i, category in enumerate(set(categories), 1):
                print(f"{i}. {category}")
            category_choice = input("请选择类别: ")
            if category_choice.isdigit() and 1 <= int(category_choice) <= len(set(categories)):
                category = list(set(categories))[int(category_choice)-1]
                results = catalog.get_products_by_category(category)
                if results:
                    print(f"\n{category}产品列表 (共{len(results)}项):")
                    for product in results:
                        print(f"- {product['product_line']} > {product['name']} ({product['status']})")
                else:
                    print(f"没有找到{category}的产品")

        elif choice == "4":
            catalog.list_all_products()

        elif choice == "5":
            filename = input("请输入导出文件名 (默认: product_catalog.json): ")
            if not filename:
                filename = "product_catalog.json"
            catalog.export_catalog(filename)

        else:
            print("无效选择")


if __name__ == "__main__":
    main()