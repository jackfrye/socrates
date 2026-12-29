module tdpram #(
    parameter WIDTH = 32,
    parameter DEPTH = 1024,
    parameter ADDR_W = $clog2(DEPTH),
    parameter RAM_STYLE = "block" // "block", "distributed", "ultra", or "auto"
) 
(
  input                      clka   ,
  input                      ena    ,
  input                      wea    ,
  input        [ADDR_W-1:0]  addra  ,  
  input        [WIDTH-1:0]   dina   ,
  output logic [WIDTH-1:0]   douta  ,

  input                      clkb   ,
  input                      enb    ,
  input                      web    ,
  input        [ADDR_W-1:0]  addrb  ,  
  input        [WIDTH-1:0]   dinb   ,
  output logic [WIDTH-1:0]   doutb  
);

  /* verilator lint_off MULTIDRIVEN */
  (* ram_style = RAM_STYLE *) reg [WIDTH-1:0] mem [0:DEPTH-1]; 
  /* verilator lint_on MULTIDRIVEN */

  always @(posedge clka)
  begin
    if(ena)
    begin
      if(wea)
      begin
        mem[addra] <= dina;
      end
      douta <= mem[addra];
    end
  end
  
  always @(posedge clkb)
  begin
    if(enb)
    begin
      if(web)
      begin
        mem[addrb] <= dinb;
      end
      doutb <= mem[addrb];
    end
  end

endmodule