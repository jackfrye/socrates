import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, ReadOnly, NextTimeStep, Edge
import random

N_VALUE = 16384

async def write_fifo(dut, value):
    dut.din.value = value
    dut.wr_en.value = 1
    await RisingEdge(dut.clk)
    dut.din.wr_en = 0

async def read_fifo(dut):
    if dut.empty.value:
        await RisingEdge(dut.clk)
        return 0, 0
    else:
        dut.rd_en.value = 1
        await RisingEdge(dut.clk)
        dut.rd_en.value = 0
        await ReadOnly()
        value = dut.dout.value
        await NextTimeStep()  # Exit ReadOnly phase before next iteration
        return 1, value

async def write_values(dut, values):
    for value in values:
        await write_fifo(dut, value)

async def read_values(dut, values):
    i = 0
    while i < len(values):
        n_empty, value = await read_fifo(dut)
        if n_empty:
            assert value == values[i]
            i += 1

@cocotb.test()
async def test_wr_rd_fifo(dut):
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())

    # Reset the DUT
    dut.rst.value = 1
    await RisingEdge(dut.clk)
    await RisingEdge(dut.clk)
    dut.rst.value = 0

    values = []
    for i in range(N_VALUE):
        values.append(random.randint(1, 2**32-1))

    wr_task = cocotb.start_soon(write_values(dut, values))
    rd_task = cocotb.start_soon(read_values(dut, values))

    await wr_task
    await rd_task        