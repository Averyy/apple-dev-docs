# limitToCountries

**Framework**: MapKit JS  
**Kind**: property  
**Role**: Interface Property

A string that constrains search results to within the provided countries or regions.

**Availability**:
- MapKit JS 5.49+

## Declaration

```
limitToCountries?: string;
```

## Discussion

The string is a comma-separated list of two-digit ISO 3166-2 country and region codes. For example, to limit search results to Germany, Belgium,  and France specify `de,be,fr`.

## See Also

### Autocomplete search filtering
- [includePhysicalFeatures](./includephysicalfeatures.md)
  A Boolean value that indicates whether the search results include physical features, such as mountain ranges, rivers, and ocean basins.
- [includePointsOfInterest](./includepointsofinterest.md)
  A Boolean value that indicates whether the search results should include points of interest.
- [includeQueries](../searchautocompleteoptions/includequeries.md)
  A Boolean value that indicates whether the search results include queries.
- [regionPriority](./regionpriority.md)
  A region priority value that controls whether results occur outside, or strictly within, the region.


---

*[View on Apple Developer](https://developer.apple.com/documentation/mapkitjs/searchoptions/limittocountries)*