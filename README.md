# 从课堂到项目：人工智能应用学习笔记

这是一个面向个人课程学习与作业提交的公开知识仓库，整理“人工智能应用”课程中的核心知识，并结合资源利用与环境方向的研究项目进行分析。

## 在线访问

- 学习笔记网站：<https://awww1233.github.io/ai-application-research-journal/>
- 微藻培养与土壤阻酸研究网站：<https://awww1233.github.io/microalgae-soil-research/>
- 3D 海上田园游戏：<https://awww1233.github.io/microalgae-soil-research/game/>
- AI 笔记站内研究主页：<https://awww1233.github.io/ai-application-research-journal/research/>
- AI 笔记站内游戏页面：<https://awww1233.github.io/ai-application-research-journal/game/>
- 扩增子分析在线复现报告：<https://awww1233.github.io/ai-application-research-journal/amplicon/>

原始外部链接也保存在 [LINKS.md](LINKS.md) 中，并可从笔记网站的“项目案例”和“链接存档”区域打开。

## 仓库内容

```text
ai-application-research-journal/
├── index.html                                  # 在线学习笔记与作业封面
├── styles.css                                  # 网站样式
├── app.js                                      # 阅读进度、章节导航、复制提示词
├── notes/
│   └── ai-application-course-notes.md          # 完整课堂知识框架与学习记录
├── research/                                   # 并入笔记站的完整研究主页副本
├── game/                                       # 并入笔记站的可玩 3D 游戏副本
├── assignments/
│   └── ai-application-course-assignment.md     # 可直接提交的课程作业
├── amplicon/                                   # microeco 扩增子分析在线复现报告
├── skills/microeco-amplicon-analysis/          # 自定义技能：定义、代码、记录、结果
└── inputs/                                     # 本次任务的原始需求
```

## 学习主题

1. 人工智能、机器学习、深度学习和生成式 AI 的关系
2. 任务定义、数据集划分、模型评价与泛化
3. 结构化提示词、上下文工程与人机协作
4. AI 应用系统架构、RAG 与智能体工作流
5. 面向科研的文献检索、图像识别与预测建模
6. 事实核验、隐私、版权、偏见、责任与部署
7. 研究网站与 3D 游戏项目的完整复盘

## 课程作业

作业题目：**从课堂到项目：人工智能应用学习总结与研究实践**

- 在线版本：打开仓库首页的“课程作业”章节
- Markdown 版本：[assignments/ai-application-course-assignment.md](assignments/ai-application-course-assignment.md)
- 课堂笔记：[notes/ai-application-course-notes.md](notes/ai-application-course-notes.md)

## 说明

本仓库未提供具体教师讲义，因此笔记依据本次人工智能应用课程的主要知识框架和学习实践进行整理。若课程有指定教材、教师课件或章节编号，可继续在 Markdown 文件中补充。

## 本地预览

这是一个纯静态网站，直接打开 `index.html` 即可。也可以在当前目录运行：

```bash
python -m http.server 8000
```

然后访问 `http://localhost:8000`。

## 发布方式

GitHub Pages 使用 `main` 分支根目录部署。

## 作者

资源利用与环境方向研究生 · GitHub: [@awww1233](https://github.com/awww1233)


## 扩增子分析技能（microeco-amplicon-analysis）

- 技能定义：`skills/microeco-amplicon-analysis/SKILL.md`
- 在线报告：<https://awww1233.github.io/ai-application-research-journal/amplicon/>
- 离线报告：`skills/microeco-amplicon-analysis/REPRODUCTION_REPORT.html`
- 执行代码：`skills/microeco-amplicon-analysis/code/`
- 运行记录：`skills/microeco-amplicon-analysis/records/`
- 结果表与图：`skills/microeco-amplicon-analysis/results/`
- 官方来源：`microeco_tutorial`、`microeco_protocol_v1`、`microeco`、`file2meco` 四个官方仓库的本地克隆（`references/sources/`）
