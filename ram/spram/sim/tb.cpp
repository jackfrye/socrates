#include "Vspram.h"
#include "verilated.h"
#include "verilated_fst_c.h"
#include <stdio.h>
#include <vector>
#include <cstdlib>

const int RAM_DEPTH = 1024;

// Keep track of simulation time
vluint64_t sim_time = 0;

int main(int argc, char** argv)
{
    Verilated::commandArgs(argc, argv);
    Verilated::traceEverOn(true);

    Vspram* dut = new Vspram();
    
    if (!dut) {
        fprintf(stderr, "Error: Failed to create DUT instance\n");
        return 1;
    }

    Verilated::traceEverOn(true);
    VerilatedFstC* tfp = new VerilatedFstC;
    dut->trace(tfp, 99);
    tfp->open("waveform.fst"); // Generates an .fst file

    printf("You ran an executable\n");

    std::vector<uint32_t> test_data;
    for(int i = 0; i < RAM_DEPTH; i=i+1)
    {
        test_data.push_back(rand());
    }
    
    int writes = 0;
    int write_cycle = 1;
    int reads = 0;
    int read_cycle = 1;

    
    // Initialize inputs
    dut->clk = 0;
    dut->rst = 1;
    uint32_t waddr = 0;
    uint32_t raddr = 0;

    while (((writes < RAM_DEPTH) || (raddr < RAM_DEPTH)) && !Verilated::gotFinish()) {
        // Toggle clock: low to high, then high to low
        dut->clk ^= 1; 
        
        // Apply reset for first few cycles
        if (sim_time > 4) {
            dut->rst = 0;

            if((sim_time % 2) == 0) //posedge 
            {
                if(writes < RAM_DEPTH)
                {
                    if(write_cycle)
                    {
                        dut->en = 1;
                        dut->wr = 1;
                        dut->dwr = test_data[writes];
                        dut->addr = waddr;

                        waddr = waddr+1;
                        writes = writes+1;
                    }
                    else
                    {
                        dut->en = 0;
                        dut->wr = 0;                    
                    }
                    write_cycle = !write_cycle;
                }
                else
                {
                    if(read_cycle)
                    {
                        dut->en = 1;
                        dut->wr = 0;
                        dut->dwr = 0x00000000;
                        dut->addr = raddr;

                        raddr = raddr+1;
                        reads = reads+1;                        
                    }
                    else
                    {
                        dut->en = 0;
                        assert(dut->drd == test_data[raddr-1]);
                    }
                    read_cycle = !read_cycle;
                }
            }
        }

        // Evaluate the model
        dut->eval();
        tfp->dump(sim_time);
        sim_time++;
    }

    tfp->close();
    dut->final();
    delete dut;
    return 0;
}