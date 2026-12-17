import os
from pathlib import Path
from cocotb_tools.runner import get_runner

def main():
    sim = os.getenv("SIM", "verilator")
    sim_dir = Path(__file__).resolve().parent

    tests = [
        "test_same_clock_sequential",
        "test_diff_clock_sequential"
    ]

    runner = get_runner(sim)
    runner.build(
        sources=[sim_dir.parent / "sdpram.sv"],
        hdl_toplevel="sdpram",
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
            hdl_toplevel="sdpram",
            test_module="tb",
            testcase=test,
            test_dir=f"sim_build/{test}",
            waves=True
        )

if __name__ == "__main__":
    main()