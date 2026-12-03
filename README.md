# Python Log Analyzer

## 1. Project Overview

使用 Python 从零开发一个日志分析工具，用于读取、解析、统计和分析 Nginx Access Log。

项目采用渐进式开发方式，从基础文件读取开始，逐步实现日志解析、数据聚合、异常处理、命令行交互和性能优化，最终能够在有限内存的环境下处理超大日志文件。

## 2. Learning Objectives

### Python Programming

- 熟练掌握 Python 基础语法
- 熟练使用 List、Dict、Set、Tuple
- 掌握函数设计与模块化编程
- 掌握面向对象编程
- 掌握文件 I/O 操作
- 掌握 Iterator 和 Generator
- 掌握正则表达式
- 掌握异常处理
- 掌握类型提示（Type Hints）
- 掌握单元测试（Unit Testing）
- 掌握命令行工具开发

### Computer Systems

- 理解文件描述符（File Descriptor）
- 理解系统调用（System Call）
- 理解用户态与内核态
- 理解 Buffer 与 Page Cache
- 理解文件读取与磁盘 I/O 机制
- 理解进程内存管理
- 理解 CPU Bound 与 I/O Bound
- 理解 OOM 的产生原因
- 掌握程序性能分析方法

### Software Engineering

- 掌握需求分析与功能拆分
- 掌握项目结构设计
- 掌握模块之间的职责划分
- 掌握时间复杂度与空间复杂度分析
- 掌握代码可读性与可维护性设计
- 掌握测试、调试与性能优化

## 3. Technical Stack

- Language: Python 3
- Environment: Linux / macOS
- Version Control: Git
- Testing: unittest / pytest
- Profiling: cProfile / tracemalloc
- Dependencies: 优先使用 Python 标准库

## 4. Functional Requirements

### 4.1 Log Reader

- 读取指定路径的日志文件
- 支持逐行读取
- 支持大文件流式处理
- 正确管理文件资源
- 处理文件不存在及权限异常
- 不允许一次性加载整个日志文件

### 4.2 Log Parser

支持解析 Nginx Access Log，提取以下字段：

- Client IP
- Timestamp
- HTTP Method
- Request URL
- HTTP Version
- HTTP Status Code
- Response Size

支持识别和处理不符合格式的日志。

### 4.3 Log Analyzer

实现以下统计功能：

- 日志总行数
- 有效请求数量
- 无效日志数量
- 独立 IP 数量
- HTTP 状态码分布
- HTTP 请求方法分布
- 请求量最高的 Top N IP
- 请求量最高的 Top N URL
- HTTP 4xx 错误率
- HTTP 5xx 错误率
- 总响应数据大小
- 指定时间范围内的请求数量

### 4.4 Log Filter

支持按照以下条件筛选日志：

- Client IP
- HTTP Method
- HTTP Status Code
- Request URL
- Start Time
- End Time

支持多个筛选条件组合使用。

### 4.5 Report Generator

- 在终端输出统计结果
- 支持 JSON 格式输出
- 支持 CSV 格式输出
- 支持将分析结果保存到文件

### 4.6 CLI

提供命令行交互能力。

预期使用方式：

    python main.py --file access.log
    python main.py --file access.log --top 10
    python main.py --file access.log --status 500
    python main.py --file access.log --format json
    python main.py --help

## 5. System Architecture

    Nginx Access Log
            |
            v
        Log Reader
            |
            v
        Log Parser
            |
            v
        Log Filter
            |
            v
        Log Analyzer
            |
            v
      Report Generator
            |
            v
        CLI Output

各模块应具有独立职责，避免将所有业务逻辑集中在一个函数或文件中。

具体实现方式由开发者自行设计。

## 6. Non-functional Requirements

### Performance

- 支持处理最大 100GB 的日志文件
- 使用流式读取，避免将整个文件加载到内存
- 避免不必要的重复文件扫描
- 分析程序的时间复杂度与空间复杂度
- 测量 CPU、内存使用率与处理速度
- 分析高基数数据对内存占用的影响

### Reliability

- 正确处理异常及非法输入
- 单行日志格式错误不应导致整个程序退出
- 正确释放文件资源
- 支持空文件
- 支持文件末尾没有换行符的情况
- 提供清晰的错误信息

### Maintainability

- 模块职责清晰
- 函数命名具有明确含义
- 使用合理的类型提示
- 避免重复代码
- 核心功能具有单元测试

## 7. Development Roadmap

### V0.1 - File Reading

- [ ] 创建 Python 项目
- [ ] 创建虚拟环境
- [ ] 准备测试日志
- [ ] 打开日志文件
- [ ] 逐行读取日志
- [ ] 统计日志总行数
- [ ] 正确关闭文件

### V0.2 - Log Parsing

- [ ] 分析 Nginx 日志格式
- [ ] 提取 Client IP
- [ ] 提取 Timestamp
- [ ] 提取 HTTP Method
- [ ] 提取 Request URL
- [ ] 提取 HTTP Status Code
- [ ] 提取 Response Size
- [ ] 设计日志数据结构

### V0.3 - Log Analysis

- [ ] 统计请求总量
- [ ] 统计 HTTP 状态码分布
- [ ] 统计 IP 请求数量
- [ ] 统计 URL 请求数量
- [ ] 实现 Top N 排序
- [ ] 统计错误率
- [ ] 实现日志筛选

### V0.4 - Reliability and Testing

- [ ] 文件异常处理
- [ ] 非法日志处理
- [ ] 边界条件处理
- [ ] 编写单元测试
- [ ] 编写集成测试

### V0.5 - Software Engineering

- [ ] 重构项目结构
- [ ] 实现模块化设计
- [ ] 实现 CLI 参数解析
- [ ] 添加 Type Hints
- [ ] 实现 JSON 输出
- [ ] 实现 CSV 输出
- [ ] 完善项目文档

### V1.0 - Performance Optimization

- [ ] 生成大规模测试日志
- [ ] 测试 1GB 日志文件
- [ ] 测试 10GB 日志文件
- [ ] 测试 100GB 日志文件
- [ ] 测量 CPU 使用率
- [ ] 测量峰值内存占用
- [ ] 测量日志处理吞吐量
- [ ] 分析时间复杂度
- [ ] 分析空间复杂度
- [ ] 定位性能瓶颈
- [ ] 实施性能优化
- [ ] 编写性能测试报告

## 8. Acceptance Criteria

项目完成后，需要达到以下目标：

- 能够独立开发一个完整的 Python CLI 工具
- 能够正确解析和统计 Nginx Access Log
- 能够处理异常日志和边界情况
- 能够在有限内存条件下处理 100GB 日志
- 能够解释程序的文件 I/O 底层机制
- 能够分析程序的时间复杂度与空间复杂度
- 能够定位程序的 CPU、内存和 I/O 瓶颈
- 能够通过单元测试验证程序正确性
- 能够在不依赖 AI 的情况下重新实现核心功能

## 9. Learning Rules

1. 所有核心代码由开发者独立编写。（用户要求的话AI可以帮写）
2. 优先查阅 Python 官方文档。
3. 遇到问题时，先独立分析和调试。
4. AI 作为技术导师和 Code Reviewer，而不是代码生成器。
5. 不理解原理的代码不直接使用。
6. 每个版本完成后进行 Code Review。
7. 每个阶段记录学习笔记和技术问题。
8. 项目完成后进行模拟技术面试。

## 10. Technical Questions

在项目开发过程中，需要逐步回答以下问题：

1. Python open() 在 Linux 内核层面做了什么？
2. 什么是文件描述符？
3. read()、readline()、readlines() 有什么区别？
4. Python 逐行读取文件时是否每次都会触发系统调用？
5. 什么是 Buffer 和 Page Cache？
6. 为什么 100GB 文件可以在 1GB 内存的机器上处理？
7. 流式读取是否一定不会产生 OOM？
8. Python Dict 底层是如何实现的？
9. 如何高效地统计 Top N 数据？
10. Iterator 和 Generator 有什么区别？
11. 如何判断程序属于 CPU Bound 还是 I/O Bound？
12. 多线程是否能够提高日志分析性能？
13. 多进程是否能够提高日志分析性能？
14. Python GIL 对程序性能有什么影响？
15. 如何定位和优化程序的性能瓶颈？

## 11. Project Status

- Current Version: V0.1
- Status: In Progress
- Current Task: File Reading and Line Counting
- Start Date: 2026-11-30
