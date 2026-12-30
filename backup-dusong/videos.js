// B 站读诵视频。增删只改这里（YouTube 系列在 series.js）。id 是 B 站视频网址里的 BV 号；p 是分集序号，单集视频不用写。
const ZHU = "BV17ojqzoEL2", zhu = "朱家小仙";       // 【经文诵读合集】
const DONG = "东东的理想世界";                      // 佛教经典合集

const GROUPS = [
  { name: "常诵", sutras: [
    { key: "xinjing", name: "心经", videos: [
      { id: "BV1FW4y1F7k3", title: "普通话诵读 7 遍", by: "音乐录", time: "18:53" },
      { id: "BV1wN411E7be", title: "读诵 3 遍", by: "VonFields", time: "4:38" },
      { id: "BV1FKkAYREeb", title: "慧平法师念诵", by: "空华觉海", time: "2:14" },
      { id: ZHU, p: 2, title: "玄奘译本念诵", by: zhu, time: "2:16" },
    ]},
    { key: "jingangjing", name: "金刚经", videos: [
      { id: "BV1Sc41167ph", title: "全文诵读", by: "诵读客", time: "48:08" },
      { id: "BV1gb4y1L7LT", title: "男声诵读，带字幕", by: "禅缘心音", time: "41:10" },
      { id: "BV1yHkvBVEhp", title: "播音员读诵", by: DONG, time: "35:16" },
      { id: ZHU, p: 1, title: "寺院诵唱，带字幕", by: zhu, time: "41:13" },
    ]},
    { key: "dabeizhou", name: "大悲咒", videos: [
      { id: "BV1XQ4y117cP", title: "法鼓山僧团念诵", by: "七月的清兵卫", time: "8:28" },
      { id: "BV1eBWF6SE3x", title: "寺院唱诵 7 遍", by: "高正仪", time: "14:32" },
      { id: ZHU, p: 3, title: "循环念诵", by: zhu, time: "29:52" },
    ]},
    { key: "amituojing", name: "阿弥陀经", videos: [
      { id: "BV1Vc411R7dp", title: "木鱼版", by: "当各勤精进", time: "15:18" },
      { id: "BV1wu4y1h7Pp", title: "经典诵读", by: "如是契心", time: "23:48" },
      { id: "BV1YnNae7ECm", title: "诵读版", by: DONG, time: "13:29" },
      { id: ZHU, p: 15, title: "佛说阿弥陀经", by: zhu, time: "12:39" },
    ]},
    { key: "pumenpin", name: "普门品", videos: [
      { id: "BV1grUmB6EFj", title: "播音员读诵", by: "万法皆空_因果不空", time: "15:22" },
      { id: "BV1Da4y1m78D", title: "完整字幕念诵", by: "renxin777", time: "15:53" },
      { id: "BV1HGChzmEah", title: "静心诵读", by: DONG, time: "16:13" },
    ]},
    { key: "yaoshijing", name: "药师经", videos: [
      { id: "BV1Nt421c7fj", title: "诵读，有字幕", by: "蓝湖住在蓝山上", time: "33:52" },
      { id: "BV1tw411F7GE", title: "经典诵读", by: "如是契心", time: "57:59" },
    ]},
    { key: "dizangjing", name: "地藏经", videos: [
      { id: "BV1G1CXByEbX", title: "播音员读诵", by: "国学宝库", time: "1:49:36" },
      { id: "BV1WTLyznEaE", title: "完整读诵", by: "知阅悦己", time: "59:38" },
      { id: "BV1RSj76SEE9", title: "庄严诵读", by: DONG, time: "2:08:39" },
      { id: ZHU, p: 4, title: "印能法师木鱼快诵", by: zhu, time: "1:12:17" },
      { id: ZHU, p: 9, title: "清晰读诵", by: zhu, time: "1:22:37" },
    ]},
    { key: "lengyanzhou", name: "楞严咒", videos: [
      { id: "BV18gBRYuECm", title: "标准读诵", by: "luoluo1216", time: "14:53" },
      { id: "BV1br3gzsECC", title: "诵读 52 分钟", by: "高能量就是我", time: "52:05" },
      { id: "BV1BLyNBXEkN", title: "女声诵读", by: DONG, time: "26:50" },
      { id: ZHU, p: 7, title: "寺院诵唱", by: zhu, time: "27:00" },
    ]},
  ]},
  { name: "更多经典", sutras: [
    { key: "lengyanjing", name: "楞严经", videos: [
      ["BV1n94y1x7F7", "43:18"], ["BV1um4y1N7E2", "51:18"], ["BV1JF411U7YG", "49:51"], ["BV1Qu41177y3", "53:21"], ["BV1zN4y1d7tq", "43:44"],
      ["BV1fz4y1T7Gx", "46:54"], ["BV1fu4y1e77B", "51:26"], ["BV1EN411q7SQ", "51:25"], ["BV1Km4y1M7s1", "57:45"], ["BV16h4y1P7Co", "42:30"],
    ].map(([id, time], i) => ({ id, title: `卷${"一二三四五六七八九十"[i]}`, by: "蓝湖住在蓝山上", time })).concat([
      { id: "BV12sxCzLEKD", title: "全十卷，男声朗读", by: DONG, time: "7:41:50" },
    ])},
    { key: "fahuajing", name: "法华经", videos: [
      ["BV1x34y1u78D", "序品", "24:54"],
      ["BV1HB4y1d72m", "方便品", "31:21"],
      ["BV1We411d7uA", "譬喻品", "40:35"],
      ["BV1QC4y1376e", "信解品", "19:19"],
      ["BV1cg4y1o7Mz", "药草喻品", "10:40"],
      ["BV1gj411e78e", "授记品", "11:40"],
      ["BV1JN4y1k7SA", "化城喻品", "35:27"],
      ["BV1jH4y1z7wa", "五百弟子受记品", "14:29"],
      ["BV1yy4y1c7ik", "授学无学人记品", "7:48"],
      ["BV13e411X7tn", "法师品", "13:30"],
      ["BV1qg4y1X76M", "见宝塔品", "15:23"],
      ["BV1fC4y1J7ve", "提婆达多品", "10:30"],
      ["BV1HN411g7mM", "劝持品", "7:38"],
      ["BV18M411D75a", "安乐行品", "18:21"],
      ["BV1Ba4y1S7Rj", "从地涌出品", "16:49"],
      ["BV17e411Q7Md", "如来寿量品", "13:48"],
      ["BV1TQ4y1h7Vq", "分别功德品", "17:00"],
      ["BV1Vu4y1b7mY", "随喜功德品", "9:11"],
      ["BV15N411u7ue", "法师功德品", "21:52"],
      ["BV1zc411X7zt", "常不轻菩萨品", "9:51"],
      ["BV1Kc41167bC", "如来神力品", "7:11"],
      ["BV1cN4y1m7ZS", "嘱累品", "3:05"],
      ["BV1Aw411P7KE", "药王菩萨本事品", "16:06"],
      ["BV1KN4y1m7an", "妙音菩萨品", "12:04"],
      ["BV12N411T7bD", "观世音菩萨普门品", "12:23"],
      ["BV12H4y1271L", "陀罗尼品", "7:44"],
      ["BV1uw411n7A4", "妙庄严王本事品", "10:03"],
      ["BV1W94y1n7zg", "普贤菩萨劝发品", "9:44"],
    ].map(([id, t, time], i) => ({ id, title: `${i + 1}　${t}`, by: "茶山听雨", time }))},
    { key: "huayanjing", name: "华严经", videos: [] },
    { key: "dabore", name: "大般若经", videos: [] },
    { key: "wuliangshou", name: "无量寿经", videos: [
      { id: "BV1LHUnBzELE", title: "播音员读诵", by: "国学精选", time: "1:50:15" },
      { id: "BV15AkxBvEvA", title: "全文读诵", by: "天天做实验", time: "1:18:58" },
    ]},
    { key: "guanjing", name: "观无量寿经", videos: [
      { id: "BV1UX436SEFQ", title: "读诵", by: "bloodflamen", time: "47:34" },
      { id: "BV1S3b56AEgx", title: "读诵，滚动字幕", by: "善润华年", time: "57:45" },
    ]},
    { key: "yuanjuejing", name: "圆觉经", videos: [
      { id: "BV1Ai421v727", title: "全文读诵，带文字", by: "殊途同归之爱", time: "1:01:17" },
    ]},
    { key: "tanjing", name: "六祖坛经", videos: [
      { id: "BV1e9rGBFE9T", title: "完整诵读", by: "账号已注销", time: "2:00:30" },
    ]},
    { key: "badaren", name: "八大人觉经", videos: [
      { id: "BV1VC4y1u7Hv", title: "佛说八大人觉经", by: "法净Chris", time: "4:10" },
    ]},
    { key: "jixiangjing", name: "吉祥经", videos: [
      { id: "BV1Ej421X7PY", title: "诵读", by: "微尘佛音", time: "4:15" },
    ]},
    { key: "puguangming", name: "普光明藏经", videos: [
      { id: "BV1gM4m1S7Vv", title: "大乘离文字普光明藏经", by: "Ater_唤醒催眠师", time: "27:29" },
    ]},
    { key: "weimojing", name: "维摩诘经", videos: [] },
    { key: "xingyuanpin", name: "普贤行愿品", videos: [] },
  ]},
];
const SUTRAS = GROUPS.flatMap(g => g.sutras);
