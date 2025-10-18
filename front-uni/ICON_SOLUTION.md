# 图标问题解决方案

## 问题描述
模拟器启动时出现tabBar图标文件未找到的错误。

## 解决方案

### 方案1：使用Emoji图标（当前方案）
已修改`pages.json`配置，使用Emoji字符作为图标：
- 🏠 首页
- 🏪 门店  
- 📢 公告
- 👤 我的

### 方案2：创建PNG图标文件
如果需要使用PNG图标，可以：

1. **使用在线工具转换SVG为PNG**
   - 访问 https://convertio.co/svg-png/
   - 上传`static/icons/`目录下的SVG文件
   - 下载24x24像素的PNG文件

2. **使用设计工具创建图标**
   - 使用Figma、Sketch等设计工具
   - 创建24x24像素的图标
   - 导出为PNG格式

3. **使用图标库**
   - 从iconfont、feather icons等图标库下载
   - 确保尺寸为24x24像素
   - 保存到`static/icons/`目录

### 方案3：使用字体图标
修改`pages.json`配置，使用Unicode字符：
```json
{
  "pagePath": "pages/index/index",
  "text": "首页"
}
```

## 文件结构
```
static/
├── icons/
│   ├── home.svg
│   ├── home-active.svg
│   ├── store.svg
│   ├── store-active.svg
│   ├── notice.svg
│   ├── notice-active.svg
│   ├── user.svg
│   └── user-active.svg
└── images/
```

## 注意事项
- 图标尺寸建议为24x24像素
- 支持PNG、JPG格式
- 确保图标路径正确
- 考虑不同设备的显示效果
