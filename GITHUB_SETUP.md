# GitHub 发布指南

## 方式一: 使用 GitHub CLI (推荐)

### 1. 安装 GitHub CLI
```bash
# macOS
brew install gh

# Windows
winget install --id GitHub.cli

# Linux
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
sudo chmod go+r /usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update
sudo apt install gh
```

### 2. 登录 GitHub
```bash
gh auth login
```

### 3. 创建仓库并推送
```bash
# 在项目目录中执行
cd /tmp/dlt-bollinger-strategy

# 创建公开仓库
gh repo create dlt-bollinger-strategy --public --source=. --remote=origin --push

# 或创建私有仓库
gh repo create dlt-bollinger-strategy --private --source=. --remote=origin --push
```

## 方式二: 手动创建

### 1. 在 GitHub 网页创建仓库
1. 访问 https://github.com/new
2. 填写仓库名称: `dlt-bollinger-strategy`
3. 选择 Public 或 Private
4. **不要**勾选 "Initialize this repository with a README"
5. 点击 "Create repository"

### 2. 推送本地代码
```bash
cd /tmp/dlt-bollinger-strategy

# 添加远程仓库 (替换 YOUR_USERNAME 为你的GitHub用户名)
git remote add origin https://github.com/YOUR_USERNAME/dlt-bollinger-strategy.git

# 推送代码
git branch -M main
git push -u origin main
```

## 方式三: 使用 SSH

如果你配置了SSH密钥：

```bash
cd /tmp/dlt-bollinger-strategy
git remote add origin git@github.com:YOUR_USERNAME/dlt-bollinger-strategy.git
git branch -M main
git push -u origin main
```

## 发布后

仓库地址将是:
- https://github.com/YOUR_USERNAME/dlt-bollinger-strategy

项目已准备就绪，包含:
- ✅ 完整的 README 文档
- ✅ 核心策略代码 (dlt_strategy.py)
- ✅ 使用示例
- ✅ 算法文档
- ✅ MIT 许可证
- ✅ 依赖配置

## 项目文件位置

所有项目文件已创建在: `/tmp/dlt-bollinger-strategy/`

你可以直接复制这个目录到你的工作空间，然后按上述步骤发布。
