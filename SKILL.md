---
name: publish-training-course
description: "Prepare a course from its original recording and courseware: deliver an edited MP4, verified PDF courseware, cover, and a course introduction ready for the training system. Optionally upload and publish to the configured training system only when the user explicitly requests it. Use for course video editing, publication-material preparation, or user-requested course publishing. 触发词：课程发布、发布课程、上架课程、课程剪辑、剪辑培训视频、课件转PDF、课程封面、课程简介、知识点时间导航、课程审阅留档、课程素材准备、上传到培训系统。另支持按需视频压缩/试压，以及除视频外的课程资料统一转为布局合理的PDF；仅在对应需求出现时启用补充规则，原默认流程不变。"
metadata:
  version: "1.7.1"
---

# Publish Training Course

## 视频处理默认设置

批量视频逐个处理，避免多个转码或全片校验同时运行。已兼容的原片尽量复用。仅剪时间段时，优先按[剪辑规则](references/video-editing.md)核验流复制，不能保证精确边界或兼容性时再转码。软件编码默认用 `libx264 -threads:v 4`，保留各任务的画质设置。线程数只限制视频编码器。PPT、代码、表格等细字录屏优先使用软件编码。超大视频且体积要求宽松时，可按[试压规则](references/video-compression.md)评估硬件编码。

## 按需补充能力与范围

原有两阶段流程、默认保留完整视频、原件保留、单课命名和发布授权规则继续适用。以下是可单独执行的补充能力；未提出对应需求时不自动启用。

- **视频压缩/试压**：用户要求减少视频体积、判断是否值得压缩或做压缩测试时，读取[视频压缩补充](references/video-compression.md)。先筛选并测试，按实测参数处理；只做建议、只做样片和整片压缩的授权分别按用户请求判断。仅压缩不触发下面的剪辑/裁边选项询问。
- **资料统一转 PDF**：用户要求批量处理非视频资料，或将 Word、Excel、HTML、Markdown 等转为布局合理的 PDF 时，读取[资料转 PDF 补充](references/materials-to-pdf.md)。PPT 仍走原有图像式 PDF 路线；其他格式按内容选择可验证的排版与转换方法，已有合格 PDF 复用。
- 补充任务按用户指定范围交付，不自动补做封面、简介、视频编辑或发布。仅做非视频资料转换时不要求读取/重编码视频。批量整理保留既有完整课程文件夹、编号和素材名，不强行套用单课成品命名，也不新建多余层级。
- 原件默认保留。只有当前任务已有明确授权时才将原件归回来源目录，或在压缩验收通过且用户明确保留安排后替换原片；本次项目的授权不继承到未来任务。缺失信息只阻塞对应项目，同一对象与范围已给出的选择不重复询问。

## Two-stage workflow

- **Stage 1 (default): prepare.** From the original recording and courseware, deliver and verify four outputs: video, PDF courseware, cover, and course introduction. Stage 1 needs no browser session, academy/category choice, corporate lecturer lookup, or publication decision, and it does not authorize any browser interaction.
- **Stage 2 (optional): upload or publish.** Only when the user explicitly asks the assistant to upload or publish in the training system. The user may publish the delivered materials themselves; never make publication a mandatory question or block Stage 1 on it. If publication was requested in this task, continue into Stage 2 after Stage 1; a later request reuses the delivered files unless a revision is requested or validation finds a problem. Follow [Stage 2 publishing](references/publishing.md).

Authorization rules shared by both stages:

- An upload-only request authorizes upload work, not `提交并发布`. Click `提交并发布` only after explicit authorization for the same course, version, and publication scope in this task; reconfirm only if that scope materially changes.
- Preserve original courseware, recordings, cover candidates, and existing outputs; always create distinct derived filenames.
- Do not install codecs/tools or bypass enterprise access controls without authorization. Never expose credentials, session tokens, private chat content, or unrelated personal information.

## Video editing choices

**Default: no edit.** Preserve the complete original timeline, including setup, waiting, silence, and post-session footage. Do not trim, split, remove segments, or crop borders unless the user explicitly requests that edit. “不需要切割” means keep the full timeline. A user-provided time range is authoritative.

Only when an edit is requested, confirm these two choices unless already stated. A pending choice blocks only the dependent video work; continue courseware reading, PDF conversion, and title/introduction drafts meanwhile.

1. **Trim mode:** `AI判断剪辑边界` or `用户提供时间轴`. In the timeline mode, ask for the exact start and end of each course or segment if not supplied. In the AI mode, remove only unambiguous invalid footage; when a segment may contain teaching content, preserve it or ask.
2. **Border crop:** `需要裁掉多余边框` or `不裁边框`. Determine the crop from representative frames of this recording; never reuse another video's rectangle. If no single safe crop preserves teaching content throughout, keep the content and report the conflict.

## Course names and deliverables

- Read the complete courseware before naming. Use its main teaching title without unrelated dates, file-version suffixes, or labels such as `培训回放`; keep a subtitle only when it distinguishes the topic.
- Do not put the lecturer in `课程名称` or the video filename. Use lecturer information only when the source materials support it; corporate lecturer identity matters only for Stage 2.
- When one event contains several courses, name each course by its own courseware topic, not the broad event name.
- Use exactly these names (the full-width brackets are literal; do not use the former `-视频`, `-资料`, or `-课件` suffixes):
  - Video: `【视频】<课程名称>.mp4`
  - Courseware: `【资料】<课程名称>.pdf`
  - Cover: `<课程名称>-封面.png` (or `.jpg` when appropriate)
  - Introduction: `<课程名称>-课程简介.txt`, containing only the paste-ready introduction
- Write outputs into the original course folder beside the sources by default. If it is not writable, say so before using another location.
- Do not create a separate publication note. Trim ranges, technical checks, and inventories are working information; report relevant verification briefly at delivery.

## Prepare and verify (Stage 1)

1. Inspect the whole original course directory without modifying it: source courseware, original recording, existing processed video, cover candidates, and notes.
2. Read the complete courseware with the appropriate presentation/document skill; do not infer facts from a filename or first slide. Convert it to `【资料】<课程名称>.pdf` by the [verified PDF route](references/pdf-conversion.md) (render slides to images, inspect, assemble). Never use WPS, including as a fallback. Verify page count, rendered pages, and readable layout.
3. Inspect video metadata, codecs, audio, and representative frames at the beginning, middle, and end.
4. Produce `【视频】<课程名称>.mp4` as upload-compatible H.264/AAC. Without a requested edit, avoid unnecessary re-encoding: use a full-duration copy, or transcode without changing content when the source is incompatible. For requested edits follow [video editing](references/video-editing.md). Verify duration, dimensions, codecs, audio, start/middle/end frames, and a full decode.
5. Cover: prefer an approved cover or a suitable 16:9 export of the first slide; otherwise use the image-generation skill. Check title text, safe margins, contrast, and thumbnail legibility.
6. Use the complete course outline to generate a single-line learner introduction and a separate full local index as described below. Drafting and local indexing need no user review. Course upload and publication approvals are unchanged.
7. Deliver links to the MP4, PDF, cover, and introduction with a brief verification result. For a single course, show the paste-ready introduction. For batches, report counts, location and exceptions once. Keep internal records local. A missing index must be disclosed but does not block delivery of the four prepared materials.

### 学员简介与内部留档

- 学员版默认采用**单行重点版**。用一段约 60～100 字的概述说明学完能解决什么问题，再接全角空格和“按时间回看”。示例 `……。　按时间回看【00:00】课程导览　【07:48】案例演示　【21:05】常见问题`。只用 `【】` 标时间，紧跟约 6～12 字的短标题，条目间隔一个全角空格。去掉换行、章节大标题、页码和管理信息，不依赖 HTML 或富文本。每小时约 10～15 个代表性时间点，优先保留关键方法与案例，按实际内容取舍。用户指定完整版时列出全部可靠时间点。
- 按成片计时。优先复用同一版本已核实的章节、字幕、审阅记录或提纲。原片时间按实际剪辑换算后核对。没有现成记录时，结合课件与成片换页、场景变化抽查关键位置。禁止均分时长或编造时间。没有可靠时间的知识点仍可留档，开始时间留空。全部无时间时仅给概述及可核实的主题，不显示时间导航。
- 只整理一次完整知识点提纲，再用 [本地脚本](scripts/course_index.py) 同时生成精简简介和完整 CSV。每门课在临时目录写 `<课程名称>-课程提纲.txt`，首段为概述，后面按主题分组。每行一个知识点，星号选入重点版，可用半角 `|` 为长标题提供学员短标题。长课支持 `HH:MM:SS`，未知时间用 `- `。

  ```text
  本课程介绍如何整理数据并核对汇总结果。
  【数据整理】
  *00:00  课程导览
  02:30  识别空值
  *07:48  案例演示如何核对两张表的汇总差异 | 对账案例
  - 课件补充练习
  ```

  从 Skill 目录执行 `python3 scripts/course_index.py "<提纲路径>" --out-dir "<原课程目录>" --duration <成片秒数>`。时长未知可省略 `--duration`。仅用户要完整导航时加 `--full`。核对计数、时间递增与边界、简介无换行、CSV 保留所有知识点，内部检查自行完成。重复运行复用相同输出，变更时保留旧版并指明本次使用的文件。仅编辑既有单行简介时复用完整留档，禁止用精选项覆盖更全的记录。
- `<课程名称>-审阅留档.csv` 为本地管理档，一行一个知识点，统一列为课程名称、课程时长、主题、开始时间、知识点。批量处理按课分别留档，按需合并。禁止将 CSV、提纲或质检信息上传为学员资料。留档不再读取视频、课件或调用模型。默认不逐帧对页、不整课转写、不做问答整理、静音清单或多页审阅表。按上文保留必要的成片和课件验收。详细审阅按需执行，单独压缩、转换资料、制作封面不触发整套流程。

## Stage 1 failure handling

- If a source recording cannot be obtained through an authorized path, report only that item and continue the rest.
- In `用户提供时间轴` mode use the supplied ranges exactly unless the user revises them; in `AI判断剪辑边界` mode preserve any boundary that remains unproven.
- If PDF rendering fails or stays visually defective, report the concrete blocker, continue the other outputs, and never label an unchecked PDF successful.
