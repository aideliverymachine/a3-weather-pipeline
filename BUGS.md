Github repository: https://github.com/aideliverymachine/a3-weather-pipeline
Bug 1: Lines 12 and 13 - latitude and longitude were switched. Noticed by just reading it. Would call wrong API without the fix, therefore retrieving the wrong variable and value.
Bug 2: Line 16 = was missing from ==. Corrected by just adding a = . Else get syntax error.
Bug 3: Line 26 - docstring and reference document https://open-meteo.com/en/docs#api_documentation specified celsius rather than farenheit as units of measure. Corrected by retyping the unit of measurement as celsius instead of farenheit in parameters section.
Bug 4: Line 32 - returned single float instead of full dict. Needed to return docstring with multiple variables including temperature, time, windspeed etc. rather than just temperature.
Bug 5: Read code from top to bottom. Checked syntax. Line 50 had code that was supposed to hand over the weather directory, however having [] around data meant that it would have been in a list instead. Just removed square brackets.
