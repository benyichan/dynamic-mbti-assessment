# dynamic-mbti-assessment

**Hermes Agent skill** — 双框架人格画像评估（MBTI × Big Five OCEAN），被动观察行为信号，自动构建认知功能堆栈分析。

## 这是什么

一个 AI Agent skill，在日常对话中**被动记录**用户的行为模式信号，持续积累后生成包含 MBTI 类型、Big Five 维度分数、Jungian 认知功能堆栈、压力反应画像的完整 HTML 报告。

区别于传统测评：不依赖用户自填问卷，而是通过真实行为模式推断人格特征。

## 核心能力

- **双框架并行** — MBTI (16 类型) + Big Five OCEAN (5 维度连续量表)，共享同一套行为观察
- **认知功能深度** — 追踪 Ni/Ne/Si/Se/Ti/Te/Fi/Fe 8 个功能的使用频率，推断 dominant → auxiliary → tertiary → inferior 堆栈
- **压力反应画像** — 基于主导功能的劣等功能掌控分析（Grip Analysis），结合 Big Five 神经质分数印证
- **双框架整合叙事** — 将 MBTI 功能 + Big Five 分数融合为统一的 Core Engine / 信息处理 / 决策模式 / 压力特征 / 固有张力 分析
- **被动观察，主动报告** — 日常对话静默记录，用户主动请求时才生成报告
- **隐私优先** — 只存行为摘要，不存原始对话，随时可查看/删除

## 安装

```bash
# Hermes Agent
hermes skills install dynamic-mbti-assessment
```

或手动复制到 `$HERMES_HOME/skills/self-diagnosis/dynamic-mbti-assessment/`。

## 使用

### 自动观察

当用户在对话中提到 MBTI、人格、Big Five 等关键词时，Skill 自动加载并开始记录行为信号。

### 生成报告

```
看看我的 MBTI
给我的人格画像
生成人格测评报告
```

或手动运行：

```bash
python scripts/generate_report.py
```

首次运行时询问你保存报告的路径，之后存在 profile 里。

### 查看快照

```
我的 MBTI 当前是什么
看一下现有数据
```

### 删除数据

```
删除人格数据
```

## 文件结构

```
dynamic-mbti-assessment/
├── SKILL.md                          # skill 入口
├── scripts/
│   └── generate_report.py            # HTML 报告生成器
├── templates/
│   └── report-template.html          # 报告 CSS 模板
└── references/
    ├── big5-framework.md             # Big Five 框架说明
    ├── big5-profile-descriptions.md  # Big Five 维度描述
    ├── compound-signals.md           # 复合信号模式匹配
    ├── jungian-functions.md          # 8 认知功能详解
    ├── mbti-framework.md             # MBTI 框架说明
    ├── signal-taxonomy.md            # 行为信号分类表
    └── type-descriptions.md          # 16 类型描述
```

## License

MIT
