王逸竹 · 个人主页

把 index.html 与 photos.json 一起放在原项目根目录。保留原有 img 文件夹。
将想公开展示的照片直接放到 img/ 中。可以使用中文、空格、数字等任意普通文件名，无需按顺序编号。
支持 JPG、JPEG、PNG、WebP、GIF、AVIF、BMP 等浏览器支持的图片。手机 HEIC 请先导出为 JPEG。
相册会展示该目录第一层的所有支持图片，请将网站图标等其他资源放在别处。发布前可去除照片的定位信息。

GitHub Pages
默认从分支发布并使用 Jekyll 时，photos.json 会在部署时自动生成。每次添加照片后将它们和主页一起提交推送，等待部署结束。
若已有 photos.json 或自定义部署配置，请先检查是否冲突。Jekyll 可能忽略以点或下划线开头的文件。
如果关闭了 Jekyll，yizhu-joy.github.io 会尝试读取同名公开仓库默认分支的 img 目录，可能受 GitHub API 限流影响。

本地预览
先解压整个 ZIP，把照片放在和 index.html 同级的 img 文件夹里。
Windows 双击 Open-Homepage.cmd 即可。它使用 Windows PowerShell 枚举 img 下的图片，把文件名写入根目录的 photos-local.js 并打开主页。增删或改名后再双击一次。普通查看时也可直接打开 index.html。
不运行脚本时，双击 index.html，在 Beyond work 点“选择 img 文件夹”。浏览器允许本地存储时会记住相邻 img 内的文件名。已有 photos-local.js 时，重新打开会优先使用它。请用 Open-Homepage.cmd 更新该列表。
有 Python 3 时也可以运行 py preview.py 或 python preview.py。打开本机页面后，添加照片只需刷新。
请勿把 photos-local.js、Open-Homepage.cmd、preview.py 或 README.txt 上传到网站。发布只需 index.html、photos.json 和 img/ 内的公开照片以及可选头像。

头像与背景
把头像和 index.html 放在同一目录。依次识别 profile.png、profile.jpg、profile.jpeg、profile.webp。没有头像时显示 YW。头像不放入 img/，以免混入生活相册。
页脚的 Pause motion 可以暂停背景光晕和线框旋转。系统设为减少动态效果时，背景自动静止。

照片墙会自动循环。将鼠标移到中间暂停，靠近左右边缘控制方向，越接近边缘越快。点击可看完整照片，手机可左右滑动。控制栏提供单独暂停键。系统启用减少动态效果时，使用箭头、键盘或滑动手动浏览。
