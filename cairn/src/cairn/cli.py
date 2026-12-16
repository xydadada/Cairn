from pathlib import Path

import click
import uvicorn

from cairn.dispatcher.logging import configure_logging
from cairn.dispatcher.scheduler.loop import DispatcherLoop
from cairn.server import db


@click.group()
def main():
    """Cairn - 基于事实图的协作探索协议。"""


@main.command()
@click.option("--host", default="127.0.0.1", show_default=True, help="监听地址")
@click.option("--port", default=8000, show_default=True, help="监听端口")
@click.option(
    "--db-path",
    type=click.Path(),
    default=str(db.DEFAULT_DB),
    show_default=True,
    help="SQLite 数据库路径",
)
@click.option("--log-level", default="info", show_default=True, help="Uvicorn 日志级别")
@click.option("--access-log/--no-access-log", default=True, show_default=True, help="启用 Uvicorn 访问日志")
def serve(host: str, port: int, db_path: str, log_level: str, access_log: bool):
    """启动 Cairn API 服务端。"""
    db.configure(Path(db_path))
    from cairn.server.app import app

    uvicorn.run(
        app,
        host=host,
        port=port,
        log_level=log_level.lower(),
        access_log=access_log,
    )


@main.command()
@click.option(
    "--config",
    "config_path",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    required=True,
    help="调度器配置文件路径",
)
@click.option("--once", is_flag=True, help="执行一轮调度后退出")
@click.option(
    "--startup-healthcheck-only",
    is_flag=True,
    help="执行启动时的执行单元健康检查后退出",
)
@click.option("--log-level", default="INFO", show_default=True, help="日志级别")
def dispatch(config_path: Path, once: bool, startup_healthcheck_only: bool, log_level: str):
    """运行 Cairn 调度器。"""
    configure_logging(log_level, bare=startup_healthcheck_only)
    loop = DispatcherLoop(config_path)
    try:
        if startup_healthcheck_only:
            loop.run_startup_healthchecks_only()
            return
        loop.run(once=once)
    except RuntimeError as exc:
        raise click.ClickException(str(exc)) from exc
