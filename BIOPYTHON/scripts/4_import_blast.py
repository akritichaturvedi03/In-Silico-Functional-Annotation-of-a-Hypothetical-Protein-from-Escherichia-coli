from Bio.Blast import NCBIWWW
from Bio import SeqIO

record = SeqIO.read("data/hypothetical_sequence.fasta", "fasta")

result_handle = NCBIWWW.qblast(
    program="blastp",
    database="nr",
    sequence=record.seq
)

with open("results/blast_result.xml", "w") as r:
    r.write(result_handle.read())

print("BLAST search completed and saved.")
