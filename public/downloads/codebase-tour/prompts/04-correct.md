这份地图把文件名当成调用证据。请重新从 app/__main__.py 追到 cli.main、router.dispatch 的真实 import 与调用。
逐一搜索 legacy_handler 和 audit 的引用，判断它们是不是活动主路径；不能仅因存在而连线。
核对 config.DATA_FILE 和 repositories.memory.load_tasks，确认数据究竟来自何处。
重写地图并列“旧说法 / 文件:行证据 / 更正”，保留原错误样本。不要增加源代码来让旧地图变得正确。
