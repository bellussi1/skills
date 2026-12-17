# release-pro — worked example

## Request

A release includes a schema change and older clients still read the old field.

## Expected approach

Ship an additive field first, keep old reads working, measure adoption and defer removal. Test the prior binary against the expanded schema.

## Failure to catch

A binary rollback cannot restore deleted data.
