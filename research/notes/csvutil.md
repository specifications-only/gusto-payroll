# Delimited exchange

[csvutil · decoder.go](https://github.com/jszwec/csvutil/blob/174da879a1f71e271d90da6e761a2a0ae0555fd6/decoder.go)

DisallowMissingColumns is independent of record alignment. A flexible reader can pad missing cells or truncate trailing cells. The decoder can derive a header from the first row.

Show employee and column errors before committing an import. Never truncate a bank allocation or tax field.
