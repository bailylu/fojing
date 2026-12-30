# 周淑芳学佛堂

国语佛经讲解的聚合播放站：<https://fj.baily.life>

18 部经咒、1278 集法师讲解，自动连播，全部放完后从头循环。视频通过 YouTube 官方播放器嵌入，版权归原作者所有，本仓库不含视频文件。

## 文件

- `public/index.html`：页面和播放逻辑
- `public/series.js`：讲解目录，每集为 `[YouTube 视频 ID, 标题, 秒数]`
- `public/manifest.json`、`public/*.png`：安装到桌面用的信息和图标
- `public/pics/`：选经按钮上的佛菩萨画像，出处见下
- `preview.cjs`：本地预览用，不发布
- `backup-dusong/`：已下架的读诵版备份，不发布
- `wrangler.toml`：Cloudflare 部署配置

## 本地预览

```bash
node preview.cjs
```

打开 <http://localhost:8877>。

## 发布

只会发布 `public/`，需要先登录 Cloudflare：

```bash
npx wrangler deploy
```

## 画像出处

都是博物馆开放使用或公有领域的古画，做过裁剪和提亮。

| 经咒 | 画像 | 来源 |
|---|---|---|
| 心经 | 水月观音，高丽，14 世纪 | [大都会博物馆 36029](https://www.metmuseum.org/art/collection/search/36029) |
| 金刚经 | 咸通九年（868）《金刚经》扉画，释迦牟尼佛说法 | 维基共享资源：大英图书馆 Or.8210/P.2 |
| 大悲咒 | 千手观音，西藏，14 世纪 | [大都会博物馆 37799](https://www.metmuseum.org/art/collection/search/37799) |
| 阿弥陀经 | 阿弥陀佛接引，中国，13 世纪 | [大都会博物馆 40448](https://www.metmuseum.org/art/collection/search/40448) |
| 普门品 | 白衣观音，元 | [克利夫兰艺术博物馆 149390](https://openaccess-api.clevelandart.org/api/artworks/149390) |
| 药师经 | 药师佛壁画，大都会博物馆藏 | 维基共享资源：Google Art Project |
| 地藏经 | 地藏菩萨，高丽，14 世纪 | [大都会博物馆 39883](https://www.metmuseum.org/art/collection/search/39883) |
| 楞严咒 | 大白伞盖佛母 | 维基共享资源：布鲁克林博物馆 |
| 楞严经 | 释迦牟尼佛与二弟子，元至明初 | [克利夫兰艺术博物馆 150844](https://openaccess-api.clevelandart.org/api/artworks/150844) |
| 法华经 | 释迦三尊之释迦牟尼佛，元 | [克利夫兰艺术博物馆 167663](https://openaccess-api.clevelandart.org/api/artworks/167663) |
| 华严经 | 毗卢遮那佛，西藏，13 至 14 世纪 | [大都会博物馆 39486](https://www.metmuseum.org/art/collection/search/39486) |
| 无量寿经 | 阿弥陀三尊，高丽，约 13 世纪 | [大都会博物馆 39882](https://www.metmuseum.org/art/collection/search/39882) |
| 观无量寿经 | 当麻曼荼罗，日本，14 世纪 | [大都会博物馆 39669](https://www.metmuseum.org/art/collection/search/39669) |
| 圆觉经 | 五髻文殊菩萨，日本，13 至 14 世纪 | [克利夫兰艺术博物馆 146011](https://openaccess-api.clevelandart.org/api/artworks/146011) |
| 六祖坛经 | 六祖慧能，日本镰仓时代 | 维基共享资源：正木美术馆藏 |
| 八大人觉经 | 释迦出山图，南宋，1244 年 | [克利夫兰艺术博物馆 145010](https://openaccess-api.clevelandart.org/api/artworks/145010) |
| 维摩诘经 | 维摩不二图，元，1308 年 | [大都会博物馆 40513](https://www.metmuseum.org/art/collection/search/40513) |
| 普贤行愿品 | 普贤菩萨，南宋 | [克利夫兰艺术博物馆 137217](https://openaccess-api.clevelandart.org/api/artworks/137217) |

## 许可

代码采用 [MIT 许可证](LICENSE)。许可证不涵盖视频和画像，视频版权归原作者所有。
