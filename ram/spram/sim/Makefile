all: compile

compile: 
	verilator -cc --exe --build --trace-fst --trace-structs --trace-max-array 65536 --trace-max-width 100000 -j 0 -CFLAGS "-g -O0" tb.cpp ../spram.sv 
run:
	./obj_dir/Vspram

clean:
	rm -rf ./obj_dir

show:
	gtkwave waveform.fst