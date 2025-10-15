# Bark 通知工作流

一个功能完整的 Bark 推送通知工作流，支持 iOS/macOS 设备的高质量通知推送。

## 🚀 功能特性

### 核心功能
- ✅ 推送通知到 iOS/macOS 设备
- ✅ 支持自定义 Bark 服务器
- ✅ 丰富的通知配置选项
- ✅ 类型安全的参数验证

### 支持的参数
- **必需参数**：设备密钥、标题、内容、声音、级别
- **可选参数**：跳转链接、自定义服务器、图标、可复制内容

### 高级功能
- 🎵 25种预定义通知声音
- 🚨 4种通知级别（含紧急通知）
- 🔗 自定义跳转链接
- 🖼️ 自定义通知图标
- 📋 可复制内容
- 🌐 自定义服务器支持

## 📋 参数说明

### 必需参数

| 参数 | 类型 | 描述 | 示例 |
|------|------|------|------|
| `device_key` | string | Bark 设备密钥 | `HUAybbM39x2xzhiFLhnoN9` |
| `title` | string | 通知标题 | `系统提醒` |
| `body` | string | 通知内容 | `这是一条重要通知` |
| `sound` | enum | 通知声音 | `alarm`, `bell`, `chime` 等 |
| `level` | enum | 通知级别 | `active`, `timeSensitive`, `critical` 等 |

### 可选参数

| 参数 | 类型 | 描述 | 示例 |
|------|------|------|------|
| `redirect_url` | string | 点击通知后跳转的链接 | `https://github.com` |
| `url` | string | 自定义 Bark 服务器地址 | `https://your-bark-server.com` |
| `icon` | string | 通知图标 URL | `https://example.com/icon.png` |
| `copy_content` | string | 可复制的内容 | `验证码：123456` |

## 🎵 声音类型

支持以下 25 种预定义声音：

- `alarm` - 闹铃
- `anticipate` - 期待
- `bell` - 铃声
- `birdsong` - 鸟鸣
- `bloom` - 绽放
- `calypso` - 卡里普索
- `chime` - 钟声
- `choo` - 火车声
- `circles` - 圆圈
- `complete` - 完成
- `hello` - 你好
- `input` - 输入
- `keys` - 按键
- `note` - 音符
- `popcorn` - 爆米花
- `pulse` - 脉冲
- `push` - 推送
- `shake` - 摇晃
- `sherbet` - 雪葩
- `silence` - 静音
- `sparkle` - 闪烁
- `spell` - 咒语
- `suspense` - 悬念
- `synth` - 合成器
- `tape` - 录音带
- `toast` - 提示
- `typewriters` - 打字机
- `update` - 更新

## 🚨 通知级别

| 级别 | 描述 | 用途 |
|------|------|------|
| `active` | 活跃 | 标准通知，正常显示 |
| `timeSensitive` | 时间敏感 | 高优先级，需要及时处理 |
| `passive` | 被动 | 低优先级，静默显示 |
| `critical` | 紧急 | 最高优先级，紧急提醒 |

## 🛠️ 安装与使用

### 1. 获取 Bark 设备密钥

1. 在 iOS/macOS 设备上安装 Bark 应用
2. 打开应用，复制设备密钥
3. 将密钥配置到工作流中

### 2. 配置工作流

#### 基础配置
```yaml
title: "Bark 通知工作流"
nodes:
  - node_id: bark#1
    task: self::bark
    inputs_from:
      - handle: device_key
        value: "你的设备密钥"
      - handle: title
        value: "测试通知"
      - handle: body
        value: "这是一条测试通知"
      - handle: sound
        value: "alarm"
      - handle: level
        value: "active"
```

#### 高级配置
```yaml
title: "Bark 通知工作流 - 完整功能"
nodes:
  - node_id: bark#1
    task: self::bark
    inputs_from:
      - handle: device_key
        value: "你的设备密钥"
      - handle: title
        value: "重要通知"
      - handle: body
        value: "请点击查看详情"
      - handle: sound
        value: "critical"
      - handle: level
        value: "critical"
      - handle: redirect_url
        value: "https://example.com"
      - handle: icon
        value: "https://example.com/icon.png"
      - handle: copy_content
        value: "可复制的内容"
      - handle: url
        value: "https://your-bark-server.com"  # 可选：自定义服务器
```

### 3. 运行工作流

在 OOMOL 平台中运行工作流，通知将立即推送到您的设备。

## 🌐 自定义服务器

如果您有自己的 Bark 服务器，可以通过 `url` 参数指定：

```yaml
- handle: url
  value: "https://your-bark-server.com"
```

如果不指定，将使用官方服务器：`https://api.day.app`

## 📱 使用场景

### 1. 系统监控
```yaml
- handle: title
  value: "服务器告警"
- handle: body
  value: "CPU 使用率超过 90%"
- handle: level
  value: "critical"
- handle: sound
  value: "alarm"
```

### 2. 验证码通知
```yaml
- handle: title
  value: "登录验证码"
- handle: body
  value: "您的验证码是 123456"
- handle: copy_content
  value: "123456"
- handle: sound
  value: "chime"
```

### 3. 内容分享
```yaml
- handle: title
  value: "文章分享"
- handle: body
  value: "推荐一篇技术文章"
- handle: redirect_url
  value: "https://example.com/article"
- handle: icon
  value: "https://example.com/article-cover.jpg"
```

## 🔧 开发指南

### 项目结构
```
├── flows/
│   ├── flow-1/           # 基础工作流
│   │   └── flow.oo.yaml
│   └── flow-2/           # 自定义服务器测试
│       └── flow.oo.yaml
├── tasks/
│   └── bark/             # Bark 通知任务
│       ├── task.oo.yaml
│       └── __init__.py
└── README.md
```

### 自定义任务
如果您需要修改或扩展功能：

1. 编辑 `tasks/bark/task.oo.yaml` 修改参数配置
2. 编辑 `tasks/bark/__init__.py` 修改业务逻辑
3. 在 `flows/` 目录下创建新的工作流配置

## 📝 依赖项

- `requests` - HTTP 请求库
- `json` - JSON 处理
- `typing` - 类型提示

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进这个工作流！

## 📄 许可证

MIT License

## 🔗 相关链接

- [Bark 官网](https://bark.day.app/)
- [Bark GitHub](https://github.com/Finb/Bark)
- [OOMOL 文档](https://docs.oomol.com/)

---

**注意**：请确保您的设备密钥安全，不要在代码中明文存储敏感信息。建议使用环境变量或密钥管理系统。