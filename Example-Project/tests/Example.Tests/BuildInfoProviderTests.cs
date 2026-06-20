using Example.Web.Services;

namespace Example.Tests;

public class BuildInfoProviderTests
{
    [Theory]
    [InlineData("1.0.0", "1.0.0")]
    [InlineData("42", "42")]
    [InlineData("  2.3.4  ", "2.3.4")]
    public void ResolveVersion_WhenConfigured_ReturnsTrimmedValue(string configured, string expected)
    {
        Assert.Equal(expected, BuildInfoProvider.ResolveVersion(configured));
    }

    [Theory]
    [InlineData(null)]
    [InlineData("")]
    [InlineData("   ")]
    public void ResolveVersion_WhenMissing_ReturnsLocalDevFallback(string? configured)
    {
        Assert.Equal("local-dev", BuildInfoProvider.ResolveVersion(configured));
    }
}
