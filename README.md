# Bark 通知工作流

基于 Bark 的推送通知工作流，用于向 iOS/macOS 设备发送通知。

## 功能说明

这个工作流提供了以下功能：

- 发送基础文本通知到 iOS/macOS 设备
- 支持不同的通知声音和级别
- 可选的自定义服务器配置
- 支持跳转链接、图标和可复制内容

## 参数配置

### 必需参数

- **device_key**: Bark 设备密钥
- **title**: 通知标题
- **body**: 通知内容
- **sound**: 通知声音
- **level**: 通知级别

### 可选参数

- **redirect_url**: 点击通知后跳转的链接
- **url**: 自定义 Bark 服务器地址
- **icon**: 通知图标 URL
- **copy_content**: 可复制的内容

## 声音选项

支持的声音类型包括：alarm, bell, chime, hello, input, keys, note, push, shake, silence, toast, update 等。

## 通知级别

- **active**: 标准通知
- **timeSensitive**: 时间敏感通知
- **passive**: 低优先级通知
- **critical**: 紧急通知

## 使用方法

### 1. 获取设备密钥

在 iOS/macOS 设备上安装 Bark 应用，获取设备密钥。

### 2. 基础配置示例

```yaml
nodes:
  - node_id: bark#1
    task: self::bark
    inputs_from:
      - handle: device_key
        value: "your_device_key"
      - handle: title
        value: "测试通知"
      - handle: body
        value: "这是一条测试通知"
      - handle: sound
        value: "alarm"
      - handle: level
        value: "active"
```

### 3. 自定义服务器

可选：通过 `url` 参数指定自己的 Bark 服务器，默认使用官方服务器。

## 项目结构

```
├── flows/
│   └── flow-1/
│       └── flow.oo.yaml
├── tasks/
│   └── bark/
│       ├── task.oo.yaml
│       └── __init__.py
└── README.md
```

## 依赖

- Python requests 库

## 相关链接

- [Bark 官网](https://bark.day.app/)
- [OOMOL 文档](https://docs.oomol.com/)