def convert(heading):
    print(heading)
    if heading[0] == " " or heading[0] != "":
        idx_my = heading.find("M")
        idx_numeral = heading.find("#")
        cantidad_numerales = heading[idx_numeral:idx_my].count("#")

        if 1 <= cantidad_numerales <= 6:
            if heading[idx_my-1] == " ":
                format = f"<h{cantidad_numerales}>" + heading[idx_my::] + f"</h{cantidad_numerales}>"
                return format
            
    return "Invalid format"
    
           

convert("####### My level 7 heading")