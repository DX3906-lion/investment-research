# Investment Research

面向 Linux x86_64 的 SuperMind 行情接入示例。仅查询日线，无交易功能。

1. 在仓库根目录运行 `bash scripts/install.sh`。也可传入原始 ZIP 路径。脚本会验证公开版 1.0 的 SHA-256，解压至项目 .agents/skills。更新时需复核摘要。首次 doctor 另行下载官方 supermind-mci，ZIP 摘要不覆盖该二进制。
2. 在私有运行环境提供 MGLLM_API_KEY，不在聊天或仓库填写。可选 JUPYTER_WORKDIR 默认 investment/research。允许 supermind.10jqka.com.cn 下载，其他服务域名按实际连接诊断核实。开启 SuperMind 研究环境。
3. 运行 `bash scripts/probe.sh`。doctor 成功后仅上传 market_probe.py 到专用目录（同名文件会覆盖）。读取四只 ETF 各 179 根前复权日线，前 59 根预热。北京时间 16 点前取截至昨日的数据。结果按运行编号写入 data，含四个 120 行 CSV 及 summary.csv，日志在 reports。核对实际截止日和交易日历，脚本不保证数据已更新或没有缺失交易日。
4. 离线测试需 pandas，在根目录运行 `python3 -m unittest discover -s tests`。测试使用构造数据，不验证远端权限。策略源码放 strategies，回测输出放 backtests。

不要将个人密钥、账户信息、原始行情或运行日志推送至公开仓库。
