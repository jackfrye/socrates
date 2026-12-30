module sync_fifo #
(
    parameter WIDTH     = 32           ,
    parameter DEPTH     = 1024         ,
    parameter ADDR_W    = $clog2(DEPTH),
    parameter RAM_STYLE = "block"       // "block", "distributed", "ultra", or "auto"
)
(
  input                    clk         ,
  input                    rst         ,

  input        [WIDTH-1:0] din         ,
  input                    wr_en       ,
  output                   full        ,
  output logic             overflow ='0,

  output       [WIDTH-1:0] dout        ,
  input                    rd_en       ,
  output                   empty       ,
  output logic             underflow='0
);

  logic [ADDR_W:0] wr_ptr='0;
  logic [ADDR_W:0] rd_ptr='0;

  assign empty = wr_ptr == rd_ptr;
  assign full  = wr_ptr[ADDR_W] != rd_ptr[ADDR_W] &
                    wr_ptr[ADDR_W-1:0] == rd_ptr[ADDR_W-1:0];

  always @(posedge clk)
  begin
    if(rst)
    begin
      wr_ptr    <= '0;
      rd_ptr    <= '0;
      overflow  <= '0;
      underflow <= '0;
    end
    else 
    begin
      if(wr_en)
      begin
        wr_ptr <= wr_ptr+1;
        if(full)
        begin
          overflow <= 1'b1;
        end
      end

      if(rd_en)
      begin
        rd_ptr <= rd_ptr+1;
        if(empty)
        begin
          underflow <= 1'b1;
        end
      end    
    end
  end

  sdpram #(
    .WIDTH     (WIDTH    ),
    .DEPTH     (DEPTH    ),
    .ADDR_W    (ADDR_W   ),
    .RAM_STYLE (RAM_STYLE)
  ) u_ram
  (
    .clka     (clk               ),
    .ena      (wr_en             ),
    .wea      (wr_en             ),
    .addra    (wr_ptr[ADDR_W-1:0]),  
    .din      (din               ),
       
    .clkb     (clk               ),
    .enb      (rd_en             ),
    .addrb    (rd_ptr[ADDR_W-1:0]),  
    .dout     (dout              )
  );


endmodule