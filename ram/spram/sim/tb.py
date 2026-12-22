import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, ReadOnly, NextTimeStep
import random

DEPTH = 1024
WIDTH = 32

async def mirror_clock(src_clk, dst_clk):
    dst_clk.value = src_clk.value
    while True:
        await Edge(src_clk)
        dst_clk.value = src_clk.value

async def write_ram_a(dut, address, value):
    dut.addr_a.value  = address
    dut.dwr_a.value   = value
    dut.wr_a.value    = 1
    dut.en_a.value    = 1
    await RisingEdge(dut.clk_a)
    dut.wr_a.value    = 0
    dut.en_a.value    = 0
    await RisingEdge(dut.clk_a)

async def write_ram_b(dut, address, value):
    dut.addr_b.value  = address
    dut.dwr_b.value   = value
    dut.wr_b.value    = 1
    dut.en_b.value    = 1
    await RisingEdge(dut.clk_b)
    dut.wr_b.value    = 0
    dut.en_b.value    = 0
    await RisingEdge(dut.clk_b)

async def read_ram_a(dut, address):
    dut.addr_a.value = address
    dut.wr_a.value   = 0
    dut.en_a.value   = 1
    await RisingEdge(dut.clk_a)
    await ReadOnly()          # Ensures all RTL non-blocking updates for this edge have settled
    val = dut.drd_a.value
    await NextTimeStep()      # Exit ReadOnly phase so future signal assignments are allowed
    return val

async def read_ram_b(dut, address):
    dut.addr_b.value = address
    dut.wr_b.value   = 0
    dut.en_b.value   = 1
    await RisingEdge(dut.clk_b)
    await ReadOnly()          # Ensures all RTL non-blocking updates for this edge have settled
    val = dut.drd_b.value
    await NextTimeStep()      # Exit ReadOnly phase so future signal assignments are allowed
    return val

@cocotb.test()
async def sequential_ram_port_a(dut):
    # Start a 10ns period clock on dut.clk
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())
    cocotb.start_soon(mirror_clock(dut.clk_a, dut.clk_b))

    # Reset the DUT
    dut.rst.value = 1
    await RisingEdge(dut.clk_a)
    await RisingEdge(dut.clk_a)
    dut.rst.value = 0
    
    values = []
    for i in range(DEPTH):
        values.append(random.randint(1, 2**32-1))

    for i in range(DEPTH):
        await write_ram_a(dut, i, values[i])

    for i in range(DEPTH):
        rd_value = await read_ram_a(dut, i)
        assert(rd_value == values[i])
