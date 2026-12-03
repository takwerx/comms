package com.atakmap.android.test;

import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;

import com.atakmap.android.comms.model.Catalog;

import org.junit.Test;

/**
 * Which sites are NOAA Weather Radio, and so get their own switch and icon.
 *
 * <p>A weather transmitter is something you listen to, not a repeater you talk on. The
 * catalog marks one with agency NOAA and a net named "WX 162.400"; a site is a
 * weather site only when every net on it is one, so a mountain that carries a repeater
 * as well stays a repeater site and is never hidden by the weather switch.
 */
public class WeatherRadioTest {

    @Test
    public void aNoaaNetIsWeather() {
        assertTrue(Catalog.weatherNet("WX 162.400", "NOAA"));
        assertTrue(Catalog.weatherNet("anything", "NOAA"));
        assertTrue(Catalog.weatherNet("anything", " noaa "));
    }

    @Test
    public void aWxNamedNetIsWeatherEvenWithoutTheAgency() {
        assertTrue(Catalog.weatherNet("WX 162.550", ""));
        assertTrue(Catalog.weatherNet("wx 162.475", null));
    }

    @Test
    public void repeaterNetsAreNotWeather() {
        assertFalse(Catalog.weatherNet("CDF C5", "CAL FIRE"));
        assertFalse(Catalog.weatherNet("OES V4", "Cal OES"));
        assertFalse(Catalog.weatherNet("WXYZ ARES", "ARES"));
        assertFalse(Catalog.weatherNet("", ""));
        assertFalse(Catalog.weatherNet(null, null));
    }

    @Test
    public void aSiteIsWeatherOnlyWhenEveryNetIs() {
        assertTrue(Catalog.allWeather(new boolean[] { true }));
        assertTrue(Catalog.allWeather(new boolean[] { true, true }));
        assertFalse(Catalog.allWeather(new boolean[] { true, false }));
        assertFalse(Catalog.allWeather(new boolean[] { false }));
    }

    @Test
    public void aSiteWithNoNetsIsNotWeather() {
        assertFalse(Catalog.allWeather(new boolean[0]));
    }
}
