module tdpram #(
  parameter integer DEPTH = 1024,
  parameter integer WIDTH = 32
) 
(
  input                            clk_a ,
  input                            rst_a ,
  input                            wr_a  ,
  input                            en_a  ,
  input        [WIDTH-1:0]         dwr_a ,
  input        [$clog2(DEPTH)-1:0] addr_a,
  output logic [WIDTH-1:0]         drd_a ,

  input                            clk_b ,
  input                            rst_b ,
  input                            wr_b  ,
  input                            en_b  ,
  input        [WIDTH-1:0]         dwr_b ,
  input        [$clog2(DEPTH)-1:0] addr_b,
  output logic [WIDTH-1:0]         drd_b 
);

  genvar g;

  logic [WIDTH-1:0] mem [DEPTH-1:0] /* verilator public */; 

  always @(posedge clk_a) 
  begin
    if (en_a & wr_a & en_b & wr_b & (addr_a == addr_b))
    begin
      mem[addr_a] <= 'x; 
    end 
    else 
    begin
      if(en_a && wr_a)
      begin
        mem[addr_a] <= dwr_a;
      end
      if(en_b && wr_b)
      begin
        mem[addr_b] <= dwr_b;
      end
    end
  end

  always @(posedge clk_a)
  begin
    if(en_a & ~wr_a)
    begin
      if(en_b & wr_b & (addr_a == addr_b))
      begin
        drd_a <= dwr_b;
      end
      else
      begin
        drd_a <= mem[addr_a];
      end
    end
  end

  always @(posedge clk_b)
  begin
    if(en_b & ~wr_b)
    begin
      if(en_a & wr_a & (addr_a == addr_b))
      begin
        drd_b <= dwr_a;
      end
      else
      begin
        drd_b <= mem[addr_b];
      end
    end
  end

endmodule