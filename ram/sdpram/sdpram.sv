module sdpram #(
    parameter WIDTH = 32,
    parameter DEPTH = 1024,
    parameter ADDR_W = $clog2(DEPTH),
    parameter RAM_STYLE = "block" // "block", "distributed", "ultra", or "auto"
) 
(
  input                      clka  ,
  input                      ena   ,
  input                      wea   ,
  input        [ADDR_W-1:0]  addra ,  
  input        [WIDTH-1:0]   din   ,
      
  input                      clkb  ,
  input                      enb   ,
  input        [ADDR_W-1:0]  addrb ,  
  output logic [WIDTH-1:0]   dout
);

  (* ram_style = RAM_STYLE *) reg [WIDTH-1:0] mem [0:DEPTH-1];

  always @(posedge clka)
  begin
    if (ena)
    begin
      if(wea)
      begin
        mem[addra] <= din;
      end
    end
  end

  always @(posedge clkb)
  begin
    if (enb)
    begin
      dout <= mem[addrb];
    end
  end

endmodule