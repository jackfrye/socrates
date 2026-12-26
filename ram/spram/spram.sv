// Based off of the Xilinx template. Hope is to sim these primitives
// with open source simulator, use in FPGA designs 

module spram #(
    parameter WIDTH = 32,
    parameter DEPTH = 1024,
    parameter ADDR_W = $clog2(DEPTH),
    parameter RAM_STYLE = "block" // "block", "distributed", "ultra", or "auto"
) (
    input  wire              clk,
    input  wire              en,
    input  wire              we,
    input  wire [ADDR_W-1:0] addr,
    input  wire [WIDTH-1:0]  din,
    output reg  [WIDTH-1:0]  dout
);

    (* ram_style = RAM_STYLE *) reg [WIDTH-1:0] mem [0:DEPTH-1];

    always @(posedge clk) begin
        if (en) begin
            if (we) begin
                mem[addr] <= din;
            end
            dout <= mem[addr]; // READ_FIRST behavior
        end
    end

endmodule
