import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, ReadOnly, NextTimeStep
import random

DEPTH = 1024
WIDTH = 32

async def write_ram(dut, address, value):
    dut.addr.value  = address
    dut.dwr.value   = value
    dut.wr.value    = 1
    dut.en.value    = 1
    await RisingEdge(dut.clk)
    dut.wr.value    = 0
    dut.en.value    = 0
    await RisingEdge(dut.clk)

async def read_ram(dut, address):
    dut.addr.value = address
    dut.wr.value   = 0
    dut.en.value   = 1
    await RisingEdge(dut.clk)
    await ReadOnly()          # Ensures all RTL non-blocking updates for this edge have settled
    val = dut.drd.value
    await NextTimeStep()      # Exit ReadOnly phase so future signal assignments are allowed
    return val

@cocotb.test()
async def basic_test(dut):
    # Start a 10ns period clock on dut.clk
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())

    # Reset the DUT
    dut.rst.value = 1
    await RisingEdge(dut.clk)
    await RisingEdge(dut.clk)

    # Release reset and verify counting
    dut.rst.value = 0

    values = []
    for i in range(DEPTH):
        values.append(random.randint(1, 2**32-1))

    for i in range(DEPTH):
        await write_ram(dut, i, values[i])

    for i in range(DEPTH):
        rd_value = await read_ram(dut, i)
        assert(rd_value == values[i])
