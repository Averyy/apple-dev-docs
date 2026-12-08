# includeQueries

**Framework**: MapKit JS  
**Kind**: property  
**Role**: Interface Property

A Boolean value that indicates whether the search results include queries.

**Availability**:
- MapKit JS 5.32.2+

## Declaration

```
includeQueries?: boolean;
```

## Discussion

This option only applies to search autocomplete. For example, if you send *cof* to [`autocomplete()`](../search/autocomplete.md), the search returns only *coffee*. If you send *cof* to [`autocomplete()`](../search/autocomplete.md) while `includeQueries` is `false`, the search returns only addresses and points of interest (given that the setting for those options is `true`) related to *cof* and not necessarily related to *coffee*.

The default value is `true`.

## See Also

### Search filtering
- [includePhysicalFeatures](./includephysicalfeatures.md)
  A Boolean value that indicates whether the search results include physical features, such as mountain ranges, rivers, and ocean basins.
- [limitToCountries](./limittocountries.md)
  A string that constrains search results to within the provided countries or regions.
- [regionPriority](./regionpriority.md)
  A region priority value that controls whether results occur outside, or strictly within, the region.


---

*[View on Apple Developer](https://developer.apple.com/documentation/mapkitjs/searchconstructoroptions/includequeries)*