& = Bitwise And
        =>performs bitwise and operations ex: a=20,b=45
               2-powers
            20=0010100
            45=0101101
            -----------
               0000100=> 4

| = Or
        =>performs bitwise OR operations ex: a=20,b=45
                    2-powers
                    20=0010100
                    45=0101101
                    -----------
                    0111101=>32+26+8+4+1=>61

<<=Left Shift
        =>perform bitwise LeftShift operation ex:a=20<<3
                a=20=10100
                  << -----
                    101000          # adds 0 last
                  << -----
                   1010000           # adds 0 last
                  << -----
                  10100000           # adds 0 last
                  ---------
                  128+0+32+0+0+0+0+0=>160

        or can use a<<b =>a* 2 power b
            a=20,b=3=>  20 * 2 Power 3
                        20 * 8=>160 


>>= Right Shift
        =>perform bitwise RightShift operation ex:a=20>>3
                        a=20=10100
                        >> -----
                            01010         # adds 0 first
                        >> -----
                            00101         # adds 0 first
                        >> -----
                            00010          # adds 0 first
                        ---------
                                2

                or can use a>>b =>a// 2 power b
                    a=20,b=3=>  20 // 2 Power 3
                                20 // 8=>2 

~ = Not
        => performs Not Operation ex:a=20
            20=00010100
            ~a=11101011     #left most bit is 1 so nagative number(use ~a=-(a+1))
            ------------
               00010100
            +1=00000001
            ------------
               00010101=>16+4+1=>21 therefore ans=-21

^ = XOR
        =>performs bitwise XOR operations ex: a=20,b=45
                    2-powers
                    20=0010100
                    45=0101101
                    -----------
                    0111001=>32+16+8+1=> 57

