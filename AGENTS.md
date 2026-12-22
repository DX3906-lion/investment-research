# 研究规范

- 使用 SuperMind 前阅读 .agents/skills/supermind-quant-developer/SKILL.md。缺失时运行 bash scripts/install.sh。
- 通过 scripts/probe.sh 检查真实连接。记录来源、复权方式、实际日期及异常。区分测试数据与真实结果。
- 仅做研究与历史回测。不要下实盘订单。勿输出密钥，勿上传仓库或无关文件至远端。
- 提交前运行 python3 -m unittest discover -s tests，检查暂存区，排除凭证、个人数据和第三方安装包。
