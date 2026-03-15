// 古文今韵 - 数据汇总入口
// 各册数据分别存储在独立文件中，此处合并为 booksData 数组供页面使用
// 数据来源：人教版统编教材（部编版）

const booksData = [
  grade7UpData,
  grade7DownData,
  {
    id: "grade8-up",
    title: "八年级上册",
    subtitle: "人教版语文",
    grade: "八年级",
    semester: "上册",
    color: "#F0AD4E",
    darkColor: "#C8841A",
    icon: "📙",
    available: false,
    articles: []
  },
  {
    id: "grade8-down",
    title: "八年级下册",
    subtitle: "人教版语文",
    grade: "八年级",
    semester: "下册",
    color: "#D9534F",
    darkColor: "#A0302C",
    icon: "📕",
    available: false,
    articles: []
  },
  {
    id: "grade9-up",
    title: "九年级上册",
    subtitle: "人教版语文",
    grade: "九年级",
    semester: "上册",
    color: "#9B59B6",
    darkColor: "#6E3380",
    icon: "📓",
    available: false,
    articles: []
  },
  {
    id: "grade9-down",
    title: "九年级下册",
    subtitle: "人教版语文",
    grade: "九年级",
    semester: "下册",
    color: "#1ABC9C",
    darkColor: "#0E8A72",
    icon: "📒",
    available: false,
    articles: []
  }
];
