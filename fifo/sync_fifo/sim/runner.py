import os
from pathlib import Path
from cocotb_tools.runner import get_runner

def main():
    sim = os.getenv("SIM", "verilator")
    sim_dir = Path(__file__).resolve().parent

    proj_root = sim_dir.parents[2] 

    # 1. Gather specific files and/or glob all .sv/.v files from other folders
    sources = [
        proj_root / "fifo" / "sync_fifo" / "sync_fifo.sv",
        proj_root / "ram" / "sdpram" / "sdpram.sv",
    ]

    tests = [
        "test_wr_rd_fifo",
    ]

    runner = get_runner(sim)
    runner.build(
        sources=sources,
        hdl_toplevel="sync_fifo",
        build_args=[
            "-sv",
            "--trace-fst",
            "--trace-structs",
            "--trace-max-array", "65536",
            "--trace-max-width", "100000",
        ],
        waves=True,
        always=True,
    )

    for test in tests:
        runner.test(
            hdl_toplevel="sync_fifo",
            test_module="tb",
            testcase=test,
            test_dir=f"sim_build/{test}",
            waves=True
        )

if __name__ == "__main__":
    main()