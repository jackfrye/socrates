import os
from pathlib import Path
from cocotb_tools.runner import get_runner

def main():
    sim = os.getenv("SIM", "verilator")
    sim_dir = Path(__file__).resolve().parent

    runner = get_runner(sim)
    runner.build(
        sources=[sim_dir.parent / "spram.sv"],
        hdl_toplevel="spram",
        build_args=["-sv", "--trace", "--trace-fst", "--trace-structs"],
        always=True,
    )

    runner.test(
        hdl_toplevel="spram",
        test_module="tb",
    )

if __name__ == "__main__":
    main()