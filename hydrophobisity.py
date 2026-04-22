from pymol import cmd

def hydrophobic_representation(obj):
    cmd.color("white", obj)
    cmd.color("yellow", obj + " and resn Cys+Met")
    cmd.color("firebrick", obj + " and resn Ile+Val+Leu+Phe+Ala+Trp")
    cmd.color("purpleblue", obj + " and resn Lys+Arg+His+Asp+Glu+Gln+Asn")

cmd.extend("hydrophobic_representation", hydrophobic_representation)