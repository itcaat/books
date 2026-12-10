printf 'model revision A\n' > model.bin
sha256sum model.bin > SHA256SUMS
sha256sum -c SHA256SUMS
printf 'changed\n' >> model.bin
sha256sum -c SHA256SUMS
