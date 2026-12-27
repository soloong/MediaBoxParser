# MediaBoxParser

**在浏览器本地检查 MP4 Box、H.264/H.265 NALU 和 YUV 像素平面。** 文件不上传，无需登录、安装或后端服务。

[在线使用](https://soloong.github.io/MediaBoxParser/) · [下载离线单文件](https://raw.githubusercontent.com/soloong/MediaBoxParser/main/docs/index.html)（另存为 `.html` 后用浏览器打开）

## 从一个样本开始

1. 打开页面后可直接使用内置花朵实拍，或打开自己的文件。
2. 在 **MP4 文件 → 封装结构** 展开 `moov → trak`，查看轨道类型、Box 释义、字段与十六进制字节。
3. 切到 **视频轨**，选择样本：对受支持的 AVC 文件可以查看 DTS/PTS、容器同步标记、IDR、Slice，以及实际引用的 PPS/SPS。播放仅用于画面对照。
4. 分析 Annex B 时直接打开 `.h264` 或 `.h265`；分析紧密排列的 8-bit 4:2:0 时打开 `.yuv`，选择 I420、NV12 或 NV21 并填写实际宽高。点击画面可核对 2×2 单元、UV 排列与原始文件偏移。

## 解析边界

- 普通 MP4 建立样本表索引；分片 MP4 仅展示封装结构。时间线显示轨道媒体时间，未应用编辑列表 `elst`。
- MP4 中的深度 Slice 分析目前支持 `avc1`；H.265 的独立入口针对 Annex B 基础层裸流，不等同于通用 HEVC MP4 解码器。
- 原始 YUV 不自带尺寸、矩阵或范围信息。本版不处理带 stride 填充、奇数宽高或 10-bit 的原始帧。YUV 来自实读字节，RGB 是按所选参数换算的值。
- 画面是否可播放取决于浏览器编解码能力；内置样片提供同源 WebM 对照，不替换被分析文件的字节。

## 构建、验证与发布

在仓库根目录执行，无需 `npm install`：

```sh
python3 build.py
node verify.cjs
```

构建仅需要 Python 3 标准库。它生成 `docs/index.html`（网页与离线版是同一文件）和本地 `MediaBoxParser-samples.zip`。回归验证需要 Node.js 和 PATH 中可用的 `ffprobe`，会核对合成片全部 285 个样本的偏移、长度、DTS、PTS 和同步标记。

GitHub Pages 可以配置为从 `main` 的 `/docs` 发布；提交重新构建的 `docs/index.html` 即可更新此发布源。如果选择从 `gh-pages` 分支根目录发布，则需同步该分支。

## 许可

应用代码采用 [MIT](LICENSE)。内置花朵样片来自 MDN 的 CC0 素材；封面、转码、原始平面及合成测试片的来源和许可详见 [MEDIA-SOURCES.txt](MEDIA-SOURCES.txt)。程序不附带 FFmpeg 或其他第三方编解码器二进制。
