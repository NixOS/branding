// svgo's default preset, keeping the attribution comment and the filter's constants as written.
// Path coordinates are screen pixels; PATH_PRECISION decimals of them are kept.
export default {
  multipass: true,
  js2svg: { pretty: true, indent: 2 },
  plugins: [
    {
      name: "preset-default",
      params: {
        overrides: {
          removeComments: false,
          cleanupNumericValues: { floatPrecision: 6 },
          convertPathData: { floatPrecision: Number(process.env.PATH_PRECISION) },
        },
      },
    },
  ],
};
