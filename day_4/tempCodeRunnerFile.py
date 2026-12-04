for barcode in barcodes:
    for n in range(2, len(barcode) + 1):
        barcode_segments = [barcode[0+i:n+i] for i in range(0, len(barcode), n)]
        print(barcode_segments)