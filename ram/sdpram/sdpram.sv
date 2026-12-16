module sdpram #(
  parameter integer DEPTH = 1024,
  parameter integer WIDTH = 32
) 
(
  input                            rst ,

  input                            clk_a  ,
  input                            wr_en_a,
  input        [WIDTH-1:0]         dwr_a  ,
  input        [$clog2(DEPTH)-1:0] addr_a ,

  input                            clk_b  ,
  input                            rd_en_b,
  input        [$clog2(DEPTH)-1:0] addr_b ,
  output logic [WIDTH-1:0]         drd_b  
);

  logic [WIDTH-1:0] mem [DEPTH-1:0] /* verilator public */; 

  always @(posedge clk_a)
  begin
    if(wr_en_a)
    begin
      mem[addr_a] <= dwr_a;
    end
  end

  always @(posedge clk_b)
  begin
    if(rd_en_b)
    begin
      drd_b <= mem[addr_b];
    end
  end


endmodule