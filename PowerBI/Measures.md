# Measures

## Latest Grocery

```dax
Latest Grocery = VAR LastKey = MAX('Public'[Period]) RETURN CALCULATE(MAX('Public'[Grocery]), 'Public'[Period]=LastKey)
```

## Latest Beverage stores

```dax
Latest Beverage stores = VAR LastKey = MAX('Public'[Period]) RETURN CALCULATE(MAX('Public'[Beverage stores]), 'Public'[Period]=LastKey)
```

## Latest Health and care

```dax
Latest Health and care = VAR LastKey = MAX('Public'[Period]) RETURN CALCULATE(MAX('Public'[Health and care]), 'Public'[Period]=LastKey)
```

## Selected channels

```dax
Selected channels = [Latest Grocery]+[Latest Beverage stores]+[Latest Health and care]
```

## Periods

```dax
Periods = DISTINCTCOUNT('Public'[Period])
```

## Case Plan INR

```dax
Case Plan INR = SUM('Company'[Plan INR])
```

## Case Net INR

```dax
Case Net INR = SUM('Company'[Net INR])
```

## Case Profit INR

```dax
Case Profit INR = SUM('Company'[Profit INR])
```

## Case Orders

```dax
Case Orders = SUM('Company'[Orders])
```

## Case Delayed

```dax
Case Delayed = SUM('Company'[Delayed])
```

## Attainment

```dax
Attainment = DIVIDE([Case Net INR],[Case Plan INR])
```

