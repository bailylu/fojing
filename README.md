# 周淑芳学佛堂

国语佛经讲解的聚合播放站：<https://fj.baily.life>

18 部经咒、1278 集法师讲解，自动连播，全部放完后从头循环。视频通过 YouTube 官方播放器嵌入，版权归原作者所有，本仓库不含视频文件。

## 文件

- `public/index.html`：页面和播放逻辑
- `public/series.js`：讲解目录，每集为 `[YouTube 视频 ID, 标题, 秒数]`
- `public/manifest.json`、`public/*.png`：安装到桌面用的信息和图标
- `public/pics/`：选经按钮上的图，由 `pics.py` 画出来，可以重新生成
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

## 许可

代码采用 [MIT 许可证](LICENSE)。许可证不涵盖视频内容，视频版权归原作者所有。
