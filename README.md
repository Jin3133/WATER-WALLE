# 🌊 WATER-WALLE: 岸基智能巡检哨兵系统

[![LoongArch](https://img.shields.io/badge/CPU-Loongson_2K0300-red.svg)](https://www.loongson.cn/)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688.svg)]()
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B.svg)]()

> **2026 年全国大学生嵌入式芯片与系统设计竞赛 (芯片应用赛道 - 龙芯中科赛题)**
> 
> **参赛团队**：WATER-WALLE

## 📖 项目简介

本项目旨在解决开放水域场景下，复杂水面垃圾（如塑料瓶、枯枝、泡沫等）的自动化巡检与定位难题，设计并实现了一款具备环境感知与自主决策能力的无人巡检设备。

传统方案往往强行在低功耗边缘端运行重型 AI 模型，导致帧率极低或硬件死机。本项目创新性地采用了 **“端云协同 (Edge-Cloud Collaboration)”** 架构：
* **边缘端（小车）**：搭载自主 LoongArch 架构 2K0300 处理器。充分发挥国产龙芯 2K0300 久久派整板功耗低于 3W 的极低功耗优势，以及千兆网口、Wi-Fi 等丰富的互联接口特性。专注高实时的环境感知、运动控制与异常初筛。
* **平台端（PC）**：承载高算力需求，部署先进的 **DINO 视觉大模型**，并结合单目几何测距算法，实现极致精度的目标检测与绝对坐标解算。

## ✨ 核心创新点

1. 🤖 **国产芯片性能使用**：在龙芯 2K0300 平台上实现底盘驱动、多传感器融合、OpenCV 视觉初筛与低延迟 HTTP 通信闭环。
2. 🧠 **端云协同的AI架构**：边缘端“见疑即报”，云端“DINO判决”，解决 Transformer 模型在嵌入式端侧算力不足的痛点。
3. 📐 **无源单目测距**：无需昂贵的激光雷达，仅利用边缘端里程计与云端二维图像的几何解算，精准输出垃圾在水面的拓扑绝对坐标。
4. 🖥️ **全息监控雷达大屏**：基于 Streamlit 打造的低延迟前端看板，实时展示现场证据、警报日志与湖面红点雷达。

## 📂 仓库目录结构

    WATER-WALLE/
    ├── edge_node/                  # 龙芯 2K0300 边缘端代码 (硬件驱动、视觉初筛、通信)
    ├── algo_models/                # PC 端 AI 算法 (DINO 推理封装、单目测距解算)
    ├── platform_service/           # PC 端总线与 UI (FastAPI 接收、Streamlit 大屏)
    ├── docs/                       # 项目文档 (API 契约、硬件连线图、测试报告)
    ├── requirements.txt            # 云端 Python 依赖清单
    └── README.md                   # 项目说明文档

*(注：DINO 模型预训练权重文件请至团队网盘下载，请勿直接 Push 至本开源仓库。)*

## 🚀 快速启动指南 (Quick Start)

### 0. 获取项目代码

    git clone https://github.com/Jin3133/WATER-WALLE.git
    cd WATER-WALLE

### 1. ☁️ 云端环境准备 (平台大屏与 AI 测距端)

请在一台带独立显卡（推荐）的 PC 上运行此端代码：

    # 1. 进入平台服务目录
    cd platform_service
    
    # 2. 安装Python依赖包
    pip install -r ../requirements.txt
    
    # 3. 启动FastAPI后端服务总线
    uvicorn main_server:app --host 0.0.0.0 --port 8000
    
    # 4. 新开一个终端，启动Streamlit监控雷达大屏
    streamlit run app.py

*(运行成功后，浏览器会自动弹开监控大屏页面，后台 FastAPI 处于监听状态等待小车接入)*

### 2. 🤖 边缘端部署 (龙芯 2K0300 久久派)

请确保龙芯开发板已预装 LoongOS 嵌入式 Linux 系统，并通过 Wi-Fi 与上述 PC 连入同一个局域网。

    # 1. SSH 登录龙芯开发板，进入边缘端目录
    cd WATER-WALLE/edge_node
    
    # 2. 配置通信 IP
    # 请打开 config.py 文件，将 SERVER_IP 修改为你刚才那台 PC 的局域网 IP (如 192.168.1.100)
    nano config.py 
    
    # 3. 启动小车主控与巡航程序
    python3 main_car.py

*(运行后，小车将开始沿岸线巡航，并在发现水面异常时自动抓拍并向 PC 端回传实况与里程数据)*