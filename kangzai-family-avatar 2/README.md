# 康仔 App · 家人 IP 照片定制 Skill

面向家庭健康档案的 Agent Skill。建档默认使用基础康仔。成员同意后，可从照片提取一件可见的衣物或配饰，生成专属康仔并预览。用户确认头像与档案归属后，由接入的 App 写入档案。

[在线展示](https://kangzai-family-avatar-skill.rustysunflower8.chatgpt.site/) · [查看 Skill 指令](SKILL.md)

## 定制案例

<img src="examples/champagne-bow.png" width="260" alt="佩戴香槟色缎面肩饰的康仔">

香槟色缎面蝴蝶结被转成康仔肩饰，保留康仔原有的眨眼表情、紫围巾和软陶造型。

## 在 Codex 中试用

1. 下载仓库，保留目录名 `kangzai-family-avatar`，把整个目录放入 `~/.codex/skills/`。
2. 在 Codex 输入 `$kangzai-family-avatar 用妈妈的桃粉蝴蝶结示例，带我试一次`。
3. 测试自己的照片时，先确认照片中人物同意，再查看配饰特征卡和生成预览。

基础渲染需要 Python 3 和 Pillow。照片读取由支持图像输入的宿主提供。实际归档由接入的 App 提供。

## 目录

- [SKILL.md](SKILL.md) — 触发条件和完整流程
- [references/](references/) — 识图、渲染、归档和作品集展示说明
- [scripts/render_avatar.py](scripts/render_avatar.py) — 本地生成透明底康仔头像
- [assets/](assets/) — 康仔与配饰图层、角色样例及[素材来源](assets/source.md)
